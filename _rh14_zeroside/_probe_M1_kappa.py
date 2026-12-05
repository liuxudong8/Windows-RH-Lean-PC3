#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
M1 的 kappa 判定探针（a! 型候选链）  —— 2026-12-05

口径来源：_rh14_zeroside/35_三层有_拆括号与线性项装配.md §7.5
    kappa := 归一化前累计误差 E 满足  E(a) ~ m(a)^kappa
    theta  = kappa/(1+kappa)          kappa=1 -> 1/2, kappa=2 -> 2/3

候选链（本探针唯一采用的模型，其余一律不算）：
    C_a: 逐次乘整数 1,2,...,a；第 j 步的步长范数 ||f_j/f_{j-1}|| = j
    链长  m(a) = a                     （有限集基数，对应第 1 条）
    累计代价 E(a) = sum_{j<=a} log j = log a!   （对应第 2 条）

三个可算量：
    (i)   alpha(a) = d log E / d log m ，看它是否按 1 + c/log a 下滑到 1（kappa=1）
    (ii)  E 的三项展开 E = a log a - a + (1/2)log(2*pi*a) + O(1/a)，验线性项存不存在
    (iii) 窗口 x^{1/2+eps/2} 里，对数修正要吃掉多少 eps

不做的：Kronecker 极限项（需要具体格，本探针没有对象）；第 1 条的 Lean 落地。
"""
import json
import math
import os
from math import log, lgamma, pi, sqrt

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
A_MAX = 2_000_000


def E_lgamma(a):
    """log(a!) 的高精度浮点值"""
    return lgamma(a + 1.0)


def E_fsum(a):
    """直接求和的交叉校验（只在小 a 上用）"""
    return math.fsum(log(j) for j in range(1, a + 1))


def alpha(a):
    """局部斜率 alpha = d log E / d log m，用几何步长的中心差分"""
    h = 0.05
    lo, hi = a * (1 - h), a * (1 + h)
    return (log(E_lgamma(hi)) - log(E_lgamma(lo))) / (log(hi) - log(lo))


def alpha_theory_1log(a):
    """E = a log a - a 时的解析斜率：alpha = log a / (log a - 1)"""
    return log(a) / (log(a) - 1.0)


def main():
    rows = []
    for k in range(1, 8):
        a = 10 ** k // 8 if k >= 6 else 10 ** k
        if a < 10:
            continue
        E = E_lgamma(a)
        m = a
        rows.append(
            {
                "a": a,
                "m": m,
                "E": E,
                "E_over_m_logm": E / (m * log(m)),
                "E_over_m2": E / (m * m),
                "alpha_num": alpha(a),
                "alpha_theory_k1_log": alpha_theory_1log(a),
                "alpha_theory_k2": 2.0,
            }
        )

    # 再加一个接近 A_MAX 的点
    a_top = A_MAX
    E_top = E_lgamma(a_top)
    rows.append(
        {
            "a": a_top,
            "m": a_top,
            "E": E_top,
            "E_over_m_logm": E_top / (a_top * log(a_top)),
            "E_over_m2": E_top / (a_top * a_top),
            "alpha_num": alpha(a_top),
            "alpha_theory_k1_log": alpha_theory_1log(a_top),
            "alpha_theory_k2": 2.0,
        }
    )
    rows.sort(key=lambda r: r["a"])

    # --- 交叉校验：fsum 与 lgamma 在小 a 上是否一致 ---
    xcheck = []
    for a in (10, 100, 1000):
        e1, e2 = E_lgamma(a), E_fsum(a)
        xcheck.append({"a": a, "E_lgamma": e1, "E_fsum": e2, "abs_diff": abs(e1 - e2)})

    # --- 主判定：alpha 与 kappa=1 的解析曲线逐点比对，再做两种外推 ---
    alphas = np.array([r["alpha_num"] for r in rows], dtype=float)
    theory1 = np.array([alpha_theory_1log(r["a"]) for r in rows], dtype=float)
    # 渐近窗口：a>=1e4 才在外推里用（a=10 时 t=1/log a=0.43，展开已失效）
    FIT_MIN = 10 ** 4
    mask = np.array([r["a"] >= FIT_MIN for r in rows])
    max_dev = float(np.max(np.abs(alphas[mask] - theory1[mask])))
    max_dev_k2 = float(np.min(np.abs(alphas[mask] - 2.0)))

    # 外推 1：alpha = kappa + c/log a（ansatz 截断，已知会偏低，列出以便对照）
    inv_log = np.array([1.0 / log(r["a"]) for r in rows], dtype=float)
    A1_ = np.vstack([np.ones_like(inv_log), inv_log]).T
    coef1, *_ = np.linalg.lstsq(A1_[mask], alphas[mask], rcond=None)
    kappa_lin, c_lin = float(coef1[0]), float(coef1[1])

    # 外推 2：alpha = kappa + c1/log a + c2/log^2 a（吃掉截断误差）
    A2_ = np.vstack([np.ones_like(inv_log), inv_log, inv_log ** 2]).T
    coef2, *_ = np.linalg.lstsq(A2_[mask], alphas[mask], rcond=None)
    kappa_quad = float(coef2[0])
    pred = A2_[mask] @ coef2
    ss_res = float(np.sum((alphas[mask] - pred) ** 2))
    ss_tot = float(np.sum((alphas[mask] - alphas[mask].mean()) ** 2))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else float("nan")

    # --- 线性项检查：E - (a log a - a) 是否 ~ (1/2) log(2 pi a) ---
    lin = []
    for r in rows:
        a = r["a"]
        resid = r["E"] - (a * log(a) - a)
        pred_resid = 0.5 * log(2 * pi * a)
        lin.append(
            {
                "a": a,
                "E_minus_main": resid,
                "half_log_2pia": pred_resid,
                "ratio": resid / pred_resid,
            }
        )

    # --- 平衡点：min_m  x/m + m log m ，看 1/2 保住多少常数 ---
    def m_opt(x):
        lo, hi = 1.0, 2.0 * sqrt(x)
        for _ in range(200):
            mid = 0.5 * (lo + hi)
            if x / (mid * mid) > (log(mid) + 1.0):
                lo = mid
            else:
                hi = mid
        return 0.5 * (lo + hi)

    window = []
    for k in (9, 12, 15, 20, 30, 60):
        x = 10.0 ** k
        m = m_opt(x)
        F = x / m + m * log(m)
        ratio = F / (2.0 * sqrt(x))          # 纯 kappa=1 的极值是 2 sqrt(x)
        delta = log(ratio) / log(x)          # 等价多出来的指数
        window.append(
            {
                "x": f"1e{k}",
                "m_over_sqrt_x": m / sqrt(x),
                "F_over_2sqrtx": ratio,
                "delta_exp": delta,
            }
        )

    result = {
        "model": {
            "chain": "a!-type: multiply integers 1..a, step norm = j",
            "m": "m(a) = a",
            "E": "E(a) = log a! = sum log j",
            "A_MAX": A_MAX,
        },
        "cross_check_fsum_vs_lgamma": xcheck,
        "table": rows,
        "kappa_identification": {
            "theory_curve": "alpha(a) = log a/(log a - 1), i.e. kappa=1, c=1",
            "max_abs_dev_vs_kappa1": max_dev,
            "max_abs_dev_vs_kappa2": max_dev_k2,
            "fit_linear_ansatz": {"kappa": kappa_lin, "c": c_lin,
                                  "note": "ansatz alpha=kappa+c/log a 截断偏低，仅作对照"},
            "fit_quadratic_ansatz": {"kappa": kappa_quad, "R2": r2},
        },
        "linear_term": lin,
        "window": window,
    }

    path_json = os.path.join(OUT_DIR, "_probe_M1_kappa.json")
    with open(path_json, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    # ---------------- 控制台输出 ----------------
    print("=" * 78)
    print("M1 kappa 探针  |  模型：a! 型链，m(a)=a，E(a)=log a!，A_MAX=%d" % A_MAX)
    print("=" * 78)
    print("\n[0] 交叉校验（lgamma vs fsum）")
    for r in xcheck:
        print("   a=%-6d E_lgamma=%.12f  E_fsum=%.12f  |d|=%.2e" %
              (r["a"], r["E_lgamma"], r["E_fsum"], r["abs_diff"]))

    print("\n[1] 主表：E、局部斜率、两种 kappa 模型下的无量纲比")
    print("   %10s %14s %9s %9s %9s %9s" % ("a", "E=log a!", "E/(a log a)", "E/a^2", "alpha_num", "alpha_k1log"))
    for r in rows:
        print("   %10d %14.6f %9.5f %9.2e %9.5f %9.5f" %
              (r["a"], r["E"], r["E_over_m_logm"], r["E_over_m2"], r["alpha_num"], r["alpha_theory_k1_log"]))

    print("\n[2] 判定：与 kappa=1 解析曲线的逐点偏差")
    print("   理论曲线 alpha = log a/(log a - 1)   (即 kappa=1, c=1)")
    print("   max |alpha_num - alpha_k1| = %.3e" % max_dev)
    print("   max |alpha_num - 2.0|      = %.3e      <- kappa=2 被排除的量级" % max_dev_k2)
    print("   一次外推 (alpha=kappa+c/log a): kappa=%.4f c=%.4f  （截断偏低，仅对照）"
          % (kappa_lin, c_lin))
    print("   二次外推 (加 1/log^2 a 项):      kappa=%.4f   R2=%.6f" % (kappa_quad, r2))
    print("   实测 alpha 顶点 %.4f 出现在 a=%d" % (rows[-1]["alpha_num"], rows[-1]["a"]))

    print("\n[3] 线性项：E - (a log a - a)  对比  (1/2)log(2*pi*a)")
    print("   %10s %18s %18s %9s" % ("a", "E-main", "half*log(2pi a)", "ratio"))
    for r in lin:
        print("   %10d %18.6f %18.6f %9.5f" % (r["a"], r["E_minus_main"], r["half_log_2pia"], r["ratio"]))

    print("\n[4] 平衡点 min_m (x/m + m log m)：1/2 保住多少，常数退化多少")
    print("   %8s %16s %16s %10s" % ("x", "m/sqrt(x)", "F_min/(2 sqrt x)", "delta_exp"))
    for r in window:
        print("   %8s %16.5f %16.4f %10.4f" %
              (r["x"], r["m_over_sqrt_x"], r["F_over_2sqrtx"], r["delta_exp"]))

    # ---------------- 作图 ----------------
    a_arr = np.array([r["a"] for r in rows], dtype=float)
    al_arr = np.array([r["alpha_num"] for r in rows], dtype=float)
    th1 = np.array([alpha_theory_1log(a) for a in a_arr])

    fig, ax = plt.subplots(1, 2, figsize=(12.5, 4.8), dpi=140)

    ax[0].semilogx(a_arr, al_arr, "o-", color="#1f4e79", label=r"measured $\alpha(a)$")
    ax[0].semilogx(a_arr, th1, "--", color="#c00000", label=r"$\kappa=1$ w/ log: $\log a/(\log a-1)$")
    ax[0].axhline(1.0, color="#2e7d32", lw=1.2, ls=":", label=r"pure $\kappa=1$")
    ax[0].axhline(2.0, color="#7b1fa2", lw=1.2, ls=":", label=r"$\kappa=2$")
    ax[0].set_xlabel("a  (= m, chain length)")
    ax[0].set_ylabel(r"local slope $\alpha = d\log E/d\log m$")
    ax[0].set_title("local exponent: drifts to 1, not toward 2")
    ax[0].legend(fontsize=8, loc="center right")
    ax[0].grid(alpha=0.3, which="both")

    ax[1].loglog(a_arr, [r["E_over_m_logm"] for r in rows], "o-", color="#1f4e79",
                 label=r"$E/(m\log m)$")
    ax[1].loglog(a_arr, [r["E_over_m2"] for r in rows], "s-", color="#c00000",
                 label=r"$E/m^{2}$")
    ax[1].axhline(1.0, color="#2e7d32", lw=1.2, ls=":")
    ax[1].set_xlabel("a")
    ax[1].set_ylabel("dimensionless ratio")
    ax[1].set_title(r"$E/(m\log m)\to1$ vs $E/m^2\to0$")
    ax[1].legend(fontsize=9)
    ax[1].grid(alpha=0.3, which="both")

    fig.tight_layout()
    path_png = os.path.join(OUT_DIR, "_probe_M1_kappa.png")
    fig.savefig(path_png)
    plt.close(fig)

    print("\n[5] 产物")
    print("   JSON: " + path_json)
    print("   PNG : " + path_png)


if __name__ == "__main__":
    main()