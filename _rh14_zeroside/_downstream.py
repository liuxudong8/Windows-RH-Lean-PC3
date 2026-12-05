import os, json
from collections import deque

J = json.load(open(r"C:\proj2\_rh14_zeroside\_rowsrc_frontier.json", encoding="utf-8"))
closure = J["closure"]; built = dict(J["built"]); imports = J["imports"]

T = r"Development\AbelianVarietyTheory\Proofs\TwistedOperators\DegreeSingleAdd.lean"
built[T] = True

def deps(rel):
    out = []
    for m in imports[rel]:
        if m == "Mathlib" or m.startswith("Mathlib."):
            continue
        d = m.replace(".", os.sep) + ".lean"
        if d in built:
            out.append(d)
    return out

# 1) DegreeSingleAdd 的下游集合
rev = {}
for r in closure:
    for d in deps(r):
        rev.setdefault(d, []).append(r)

seen = {T}; q = deque([T])
while q:
    x = q.popleft()
    for y in rev.get(x, []):
        if y not in seen:
            seen.add(y); q.append(y)
downstream = seen - {T}
print("downstream total:", len(downstream))

# 2) 其中现在"所有依赖都已建"的
direct_ok = []
for r in downstream:
    if all(built[d] for d in deps(r)):
        direct_ok.append(r)

SRC = r"F:\F\BSD_GRH_RH\RH_14\lean\src"
print("now-unblocked (all deps built):", len(direct_ok))
for r in sorted(direct_ok, key=lambda x: os.path.getsize(os.path.join(SRC, x))):
    sz = os.path.getsize(os.path.join(SRC, r))
    print("  %8d  %s" % (sz, r))

json.dump(sorted(direct_ok), open(r"C:\proj2\_rh14_zeroside\_downstream_ready.json","w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("wrote _downstream_ready.json")
