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
TGT = [t.replace("/", os.sep) for t in TGT]

for t in TGT:
    seen = {t}; q = deque([t]); unbuilt = set()
    while q:
        x = q.popleft()
        for d in kids(x):
            if d == x: continue
            if not built.get(d, False):
                unbuilt.add(d)
                if d not in seen:
                    seen.add(d); q.append(d)
            else:
                if d not in seen:
                    seen.add(d); q.append(d)
    tot = len(seen)
    print("%-4d unbuilt / %-4d in-subtree  %s" % (len(unbuilt), tot, t.split(os.sep)[-1]))
