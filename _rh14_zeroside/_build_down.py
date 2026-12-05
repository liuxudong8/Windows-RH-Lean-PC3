import os, json, subprocess, time, sys
from collections import deque
from concurrent.futures import ThreadPoolExecutor

ROOT = r"F:\F\BSD_GRH_RH\RH_14\lean"
SRC = os.path.join(ROOT, "src")
LIB = os.path.join(ROOT, ".lake", "build", "lib", "lean")
LEAN = r"C:\Users\shtcl\.elan\toolchains\leanprover--lean4---v4.33.1\bin\lean.exe"
PKGS = ["aesop","batteries","Cli","importGraph","LeanSearchClient","mathlib","plausible","proofwidgets","Qq"]
LP = [LIB, SRC] + [os.path.join(ROOT, ".lake", "packages", p, ".lake", "build", "lib", "lean") for p in PKGS]
ENV = dict(os.environ); ENV["LEAN_PATH"] = ";".join(LP)

J = json.load(open(r"C:\proj2\_rh14_zeroside\_rowsrc_frontier.json", encoding="utf-8"))
IMPORTS = J["imports"]; closure = set(J["closure"])

T = r"Development\AbelianVarietyTheory\Proofs\TwistedOperators\DegreeSingleAdd.lean"

def olean(rel):
    return os.path.join(LIB, rel[:-5] + ".olean")

def kids(rel):
    out = []
    for m in IMPORTS[rel]:
        if m == "Mathlib" or m.startswith("Mathlib."):
            continue
        d = m.replace(".", os.sep) + ".lean"
        if d in closure:
            out.append(d)
    return out

# 目标树：8 个子树 + 直接下游
goals = [
 "Formalism/SharpRestriction/Divisibility/SchurIrreducible.lean",
 "Formalism/LocalToGlobal/BesselHermitianTheta/DefsReal.lean",
 "Development/AbelianVarietyTheory/Proofs/TwistedOperators/SymbolCongr.lean",
 "Development/AbelianVarietyTheory/Proofs/TwistedOperators/ProdXEqMonomial.lean",
 "Development/AbelianVarietyTheory/Proofs/TwistedOperators/UgMemSpanListProd.lean",
 "Development/AbelianVarietyTheory/Proofs/TwistedOperators/ProdPLinIsHomogeneous.lean",
 "Development/AbelianVarietyTheory/Proofs/TwistedOperators/SymmetrisationEquivariant.lean",
 "Development/AbelianVarietyTheory/Proofs/TwistedOperators/SymmetrisationInjective.lean",
]
goals = [g.replace("/", os.sep) for g in goals]

treeset = set()
for g in goals:
    st = {g}; q = deque([g])
    while q:
        x = q.popleft()
        for d in kids(x):
            if d not in st:
                st.add(d); q.append(d)
    treeset |= st

# 去重 + 只保留缺 olean 的
need = set(d for d in treeset if not os.path.exists(olean(d)))
print("targets need build:", len(need), flush=True)

done = set(d for d in treeset if os.path.exists(olean(d)))
fail = {}
t0 = time.time()

while need:
    layer = [d for d in need if all((k in done) or (k not in need) for k in kids(d))]
    if not layer:
        print("DEADLOCK, remaining", len(need), flush=True)
        for d in sorted(need)[:20]: print("  stuck:", d, flush=True)
        break
    # 按尺寸降序，先啃大的
    layer.sort(key=lambda x: -os.path.getsize(os.path.join(SRC, x)))

    def build(rel):
        src = os.path.join(SRC, rel); op = olean(rel)
        os.makedirs(os.path.dirname(op), exist_ok=True)
        r = subprocess.run([LEAN, "-o", op, src], cwd=ROOT, env=ENV,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=900)
        return rel, r.returncode, (r.stderr or "") + (r.stdout or ""), (os.path.getsize(op) if os.path.exists(op) else 0)

    with ThreadPoolExecutor(max_workers=6) as ex:
        for rel, rc, msg, sz in ex.map(build, layer):
            need.discard(rel)
            if rc == 0 and sz > 0:
                done.add(rel)
            else:
                fail[rel] = (rc, msg[-2000:])
            print("%s %8d %6.1fs-acc %s" % ("OK " if rc == 0 else "ERR", sz, time.time()-t0, rel.split(os.sep)[-1]), flush=True)

print("==== elapsed %.1f min ====" % ((time.time()-t0)/60), flush=True)
print("built:", len(done) - len([d for d in treeset if d not in need]) , flush=True)
print("FAILED:", len(fail), flush=True)
for k, v in fail.items():
    print("---", k, "rc", v[0], flush=True)
    print(v[1][:600], flush=True)
json.dump({k: v for k, v in fail.items()}, open(r"C:\proj2\_rh14_zeroside\_down_fail.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
