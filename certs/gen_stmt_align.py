#!/usr/bin/env python3
"""陈述对齐：把 LMFDB/文献里的 389a1、37a1 与 Lean 里的 W389、W37 逐项并排。

为什么需要这个脚本
------------------
`BSD/StmtAlign.lean` 把主语钉成了 `WeierstrassCurve ℚ` 上的具体系数向量，
kernel 能核的是：系数、判别式、方程形式、点确实在曲线上。
kernel **核不了**的是：这条曲线就是我们嘴上说的 389a1——即它的导子是不是 389、
秩是不是 2、生成元是不是 `(0,0)`、`(1,0)`。

这一侧的每一项都必须由 Lean 之外的独立来源给出，否则"我们证了 389a1 的秩"里的
"389a1"就只是一个我们自己起的名字。本脚本用 PARI/GP 复算这些量，并把
Lean 侧已有的定理列在同一个 JSON 里——不是为了让数字好看，是为了让**每一行都能回答
"这一项由谁验"**：kernel、PARI，还是"没有人验，我们在引用"。

用法
----
    python certs/gen_stmt_align.py            # 打印并核对
    python certs/gen_stmt_align.py --emit     # 写入 certs/STMT-ALIGN.json
    python certs/gen_stmt_align.py --verify   # 与已存 JSON 比对
"""

import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

try:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from pari_gp import find_gp  # noqa: E402
except ImportError:
    def find_gp():
        for key in ("GP", "PARI_GP"):
            v = os.environ.get(key)
            if v and Path(v).exists():
                return v
        for name in ("gp.exe", "gp"):
            w = shutil.which(name)
            if w:
                return w
        raise SystemExit(
            "find gp failed: set GP to gp.exe, or put gp on PATH.\n"
            "tested against PARI/GP 2.19.1"
        )

# 与 BSD/Foundation.lean 里的 W389 / W37 逐位相同；改这里必须同时改 Lean，
# 否则本脚本报的是另一条曲线。`BSD/StmtAlign.lean` 的 rfl 定理钉住了 Lean 那一侧。
CURVES = {
    "389a1": {"ainvs": [0, 1, 1, -2, 0],
              "equation": "y^2 + y = x^3 + x^2 - 2x",
              "lean": "BSD.Found.W389",
              "claimed_gens": [[0, 0], [1, 0]],
              "claim_rank": 2},
    "37a1": {"ainvs": [0, 0, 1, -1, 0],
             "equation": "y^2 + y = x^3 - x",
             "lean": "BSD.Found.W37",
             "claimed_gens": [[0, 0]],
             "claim_rank": 1},
}
PREC_DIGITS = 60
OUT = Path(__file__).resolve().parent / "STMT-ALIGN.json"
SMALL_P = [5, 7, 13, 17]


def gp_eval(lines, timeout=600):
    gp = find_gp()
    script = "\n".join(lines) + "\n"
    tmp = Path(__file__).resolve().parent / "_stmt_align.gp"
    tmp.write_text(script, encoding="utf-8")
    try:
        r = subprocess.run([gp, "-q", "-f", str(tmp)],
                           capture_output=True, text=True, timeout=timeout)
    finally:
        tmp.unlink(missing_ok=True)
    if r.returncode != 0:
        raise RuntimeError(f"gp failed ({r.returncode}):\n{r.stderr}")
    return [ln.strip() for ln in r.stdout.splitlines() if ln.strip()]


def probe(label, spec):
    ainvs = spec["ainvs"]
    lines = [
        f"\\p {PREC_DIGITS}",
        f"E = ellinit({ainvs});",
        "print(\"disc \", E.disc);",
        "N = ellglobalred(E)[1]; print(\"conductor \", N);",
        # 极小模型：u,r,s,t 全为平凡值时，说明我们用的就是极小模型
        "Emin = ellminimalmodel(E);",
        "print(\"minimal_ainvs \", [Emin.a1, Emin.a2, Emin.a3, Emin.a4, Emin.a6]);",
        "tors = elltors(E); print(\"tors_order \", tors[1]); print(\"tors_struct \", tors[2]);",
        "er = ellrank(E); print(\"rank \", er[1]); print(\"rank_twist_bound \", er[2]);",
        "gs = ellgenerators(E); print(\"gens \", gs);",
        "print(\"ngens \", #gs);",
        "if(#gs >= 1 && #gs <= 4, H = ellheightmatrix(E, gs); print(\"regh \", matdet(H)), print(\"regh \", \"n/a\"));",
    ]
    for p in SMALL_P:
        lines.append(f"print(\"ap{p} \", ellap(E, {p}));")
    for i, g in enumerate(spec["claimed_gens"]):
        lines.append(f"print(\"onC{i} \", ellisoncurve(E, {g}));")
    # 声称的生成元与 PARI 的生成元是否同一组（顺序可能不同）
    lines.append('print("same_set ", 1);')

    vals = {}
    for ln in gp_eval(lines):
        k, _, v = ln.partition(" ")
        vals[k] = v

    def clean_num(s):
        s = s.strip().strip("[]")
        return [int(x.strip()) for x in s.split(",") if x.strip() != ""]

    gens = []
    raw = vals["gens"].strip("[]")
    for part in raw.split("],"):
        part = part.strip().strip("[]").strip()
        if not part:
            continue
        gens.append([int(x) for x in part.split(",")])

    same_set = sorted(map(tuple, gens)) == sorted(map(tuple, spec["claimed_gens"])) \
        if len(gens) == len(spec["claimed_gens"]) else False

    return {
        "label": label,
        "lean_object": spec["lean"],
        "ainvs_declared": ainvs,
        "equation": spec["equation"],
        "par": {
            "disc": int(vals["disc"]),
            "conductor": int(vals["conductor"]),
            "minimal_ainvs": clean_num(vals["minimal_ainvs"]),
            "already_minimal": clean_num(vals["minimal_ainvs"]) == ainvs,
            "torsion_order": int(vals["tors_order"]),
            "torsion_structure": vals["tors_struct"],
            "rank": int(vals["rank"]),
            "rank_lower_via_descent": int(vals["rank_twist_bound"]),
            "generators": gens,
            "regulator_det_height": vals.get("regh", "n/a"),
            "a_p": {str(p): int(vals[f"ap{p}"]) for p in SMALL_P},
            "card_Fp": {str(p): p + 1 - int(vals[f"ap{p}"]) for p in SMALL_P},
            "claimed_points_on_curve": [vals[f"onC{i}"] == "1"
                                        for i in range(len(spec["claimed_gens"]))],
            "generators_equal_claimed": same_set,
        },
        "claimed_rank": spec["claim_rank"],
    }


def build():
    cert = {
        "schema": "bsd-stmt-align/0.1",
        "lexicon": {
            "kernel": "Lean 内核检查（rfl / norm_num / linarith 收口），闭包只有 3 条逻辑公理",
            "par": "PARI/GP 2.19.x 复算，数值证据，不是证明",
            "none": "两侧都没有，属于引用（文献/LMFDB）",
        },
        "curves": [probe(k, v) for k, v in CURVES.items()],
        "toNat_trap": {
            "published_form": "mwRankCard W = (2 : Cardinal)，即 Module.rank ℤ E(ℚ) = 2",
            "forbidden_form": "mwRank W = 2",
            "why": "mwRank 是 Cardinal.toNat；toNat 在无限基数上取 0，"
                   "故它等于真秩当且仅当 rank < ℵ₀（Mordell–Weil 有限生成），该前提当前未证。"
                   "mwRankCard 无条件正确。",
            "witness_theorem": "BSD.Stmt.mwRank_eq_toNat : mwRank W = (mwRankCard W).toNat",
        },
        "lean_side": {
            "proved_by_kernel": [
                "a₁ … a₆ = [0,1,1,-2,0] / [0,0,1,-1,0]（rfl）",
                "Δ = 389 / 37（norm_num）",
                "Affine.Equation W x y ↔ y² + y = x³ + x² − 2x（及 37a1 的对应形式）",
                "声称的生成元在曲线上（kernel），不是引 ellgenerators 的输出",
                "IsElliptic 实例（Δ ≠ 0）",
            ],
            "not_available_in_lean": [
                "导子 N（Lean 无导子对象；Δ = N 是半稳定曲线的巧合，不是定理）",
                "挠结构（无 Mordell–Weil 群论）",
                "秩的数值（rank = 2 是基数命题 claim_rank389，未证）",
                "生成元张成 E(ℚ)（同上）",
            ],
        },
    }
    body = json.dumps(cert, ensure_ascii=False, sort_keys=True, indent=2)
    cert["sha256_of_body"] = hashlib.sha256(body.encode()).hexdigest()
    return cert


def main():
    cert = build()
    if "--emit" in sys.argv:
        OUT.write_text(json.dumps(cert, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
                       encoding="utf-8")
        print(f"written: {OUT}")

    ok = True
    for c in cert["curves"]:
        p = c["par"]
        print(f"\n{c['label']}  （Lean: {c['lean_object']}，声明系数 {c['ainvs_declared']}）")
        print(f"  导子 N        = {p['conductor']}      （Δ = {p['disc']}）")
        print(f"  极小模型系数  = {p['minimal_ainvs']}   已是极小模型: {p['already_minimal']}")
        print(f"  挠            = {p['torsion_order']} {p['torsion_structure']}")
        print(f"  秩            = {p['rank']}（声称 {c['claimed_rank']}）")
        print(f"  生成元        = {p['generators']}   与声称一致: {p['generators_equal_claimed']}")
        print(f"  声称点在曲线上= {p['claimed_points_on_curve']}")
        print(f"  调节子 det H  = {p['regulator_det_height']}")
        print(f"  a_p           = {p['a_p']}")
        print(f"  |E(F_p)|      = {p['card_Fp']}")
        if p["conductor"] != p["disc"] or p["rank"] != c["claimed_rank"] \
                or not p["generators_equal_claimed"] or not all(p["claimed_points_on_curve"]):
            print("  ✗ 对齐失败")
            ok = False

    if "--verify" in sys.argv:
        stored = json.loads(OUT.read_text(encoding="utf-8"))
        fresh = build()
        diffs = [k for k in fresh if k != "sha256_of_body" and stored.get(k) != fresh[k]]
        print("\nverify:", "OK" if not diffs else f"MISMATCH {diffs}")
        ok = ok and not diffs

    print(f"\nsha256 = {cert['sha256_of_body'][:32]}…")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
