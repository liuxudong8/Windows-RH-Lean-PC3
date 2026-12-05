import json, os
from collections import deque

B = r"C:\proj2\_rh14_zeroside"
J = json.load(open(os.path.join(B, "_rowsrc_frontier.json"), encoding="utf-8"))
closure = set(J["closure"]); imports = J["imports"]
F = json.load(open(os.path.join(B, "_down_fail.json"), encoding="utf-8"))

DL = os.path.join("Formalism", "LocalRingCardinality", "DataLevel.lean")
NEG = os.path.join("Formalism", "TameInertiaTowers", "CentralOrderTwo", "NegOneNeOneUnitsZmodFour.lean")

roots = {k for k in F if k.endswith("NegOneNeOneUnitsZmodFour.lean") or
         (k.endswith("Statement.lean") and "GaloisCohomology" in k) or
         k.endswith("DataLevel.lean")}
casc = [k for k in F if k not in roots]

def reachset(start):
    seen = {start}; q = deque([start])
    # 反向可达：谁在闭包里依赖 start
    rev = {}
    for r in closure:
        for m in imports.get(r, []):
            if m == "Mathlib" or m.startswith("Mathlib."):
                continue
            d = m.replace(".", os.sep) + ".lean"
            rev.setdefault(d, []).append(r)
    while q:
        x = q.popleft()
        for y in rev.get(x, []):
            if y not in seen:
                seen.add(y); q.append(y)
    return seen

Rneg = reachset(NEG)
Rdl = reachset(DL)
only_dl = [c for c in casc if c in Rdl and c not in Rneg]
both = [c for c in casc if c in Rdl and c in Rneg]
neither = [c for c in casc if c not in Rdl and c not in Rneg]
print("cascade:", len(casc))
print("  依赖 DataLevel 且不依赖 NegOneNeOne（修 DataLevel 即可解锁）:", len(only_dl))
print("  两个都依赖（必须都修）:", len(both))
print("  两个都不依赖（另有原因）:", len(neither))
for c in neither[:8]:
    print("    ", c)
