import os, json
from collections import deque

J = json.load(open(r"C:\proj2\_rh14_zeroside\_rowsrc_frontier.json", encoding="utf-8"))
closure = J["closure"]; built = dict(J["built"]); imports = J["imports"]
T = r"Development\AbelianVarietyTheory\Proofs\TwistedOperators\DegreeSingleAdd.lean"
built[T] = True

def kids(rel):
    out = []
    for m in imports[rel]:
        if m == "Mathlib" or m.startswith("Mathlib."):
            continue
        d = m.replace(".", os.sep) + ".lean"
        if d in built:
            out.append(d)
    return out

# 反向：谁直接 import T
direct = [r for r in closure if T in kids(r)]
print("direct importers of T:", len(direct), direct)

# 二层
lvl2 = [r for r in closure if any(x in kids(r) for x in direct) and r != T and r not in direct]
print("layer-2 count:", len(lvl2))

# 8 个子树的未建并集
TGT = [
 "Formalism/SharpRestriction/Divisibility/SchurIrreducible.lean",
 "Formalism/LocalToGlobal/BesselHermitianTheta/DefsReal.lean",
 "Development/AbelianVarietyTheory/Proofs/TwistedOperators/SymbolCongr.lean",
 "Development/AbelianVarietyTheory/Proofs/TwistedOperators/ProdXEqMonomial.lean",
 "Development/AbelianVarietyTheory/Proofs/TwistedOperators/UgMemSpanListProd.lean",
 "Development/AbelianVarietyTheory/Proofs/TwistedOperators/ProdPLinIsHomogeneous.lean",
 "Development/AbelianVarietyTheory/Proofs/TwistedOperators/SymmetrisationEquivariant.lean",
 "Development/AbelianVarietyTheory/Proofs/TwistedOperators/SymmetrisationInjective.lean",
]
U = set()
for t in TGT:
    t = t.replace("/", os.sep)
    seen = {t}; q = deque([t])
    while q:
        x = q.popleft()
        for d in kids(x):
            if d not in seen:
                seen.add(d); q.append(d)
            if not built.get(d, False):
                U.add(d)
print("union of unbuilt across 8 subtrees:", len(U))
sz = 0
for u in U:
    p = os.path.join(r"F:\F\BSD_GRH_RH\RH_14\lean\src", u)
    if os.path.exists(p): sz += os.path.getsize(p)
print("total bytes:", sz, "= %.1f MB" % (sz/1e6))
print("serial est (18s):", len(U)*18/3600, "h")
