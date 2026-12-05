import os, json

J = json.load(open(r"C:\proj2\_rh14_zeroside\_rowsrc_frontier.json", encoding="utf-8"))
closure = set(J["closure"])
built = dict(J["built"])
imports = J["imports"]

def deps_in(rel):
    out = []
    for m in imports[rel]:
        if m == "Mathlib" or m.startswith("Mathlib."):
            continue
        d = m.replace(".", os.sep) + ".lean"
        if d in closure:
            out.append(d)
        else:
            # external / missing file: treat as unavailable -> block only if it is a library module
            pass
    return out

pending = set(r for r in closure if not built.get(r, False))
remaining_dep_count = {}
for r in pending:
    remaining_dep_count[r] = sum(1 for d in deps_in(r) if not built.get(d, False))

waves = []
cur = [r for r in pending if remaining_dep_count[r] == 0]
waves.append(sorted(cur))
pending -= set(cur)
for r in pending:
    remaining_dep_count[r] -= sum(1 for d in deps_in(r) if d in set(cur))

n_extra = 0
while pending:
    nxt = [r for r in pending if remaining_dep_count[r] == 0]
    if not nxt:
        print("STUCK: %d files cannot be ordered (cyclic or missing external dep)" % len(pending))
        for r in sorted(pending)[:10]:
            print("   ", r, imports[r])
        break
    waves.append(sorted(nxt))
    pending -= set(nxt)
    for r in pending:
        remaining_dep_count[r] -= sum(1 for d in deps_in(r) if d in set(nxt))

print("WAVES", len(waves))
print("TOTAL UNBUILT", sum(len(w) for w in waves))
tot = 0
for i, w in enumerate(waves):
    tot += len(w)
    print(f"  wave {i+1:>2}: {len(w):>6} files   cum {tot:>6}")

# depth measure: longest path from leaf
memo = {}
def depth(r):
    if r in memo:
        return memo[r]
    memo[r] = 0
    ds = [depth(d) + 1 for d in deps_in(r) if not built.get(d, False) and d not in memo or True]
    d = 0
    for dd in deps_in(r):
        if built.get(dd, False):
            continue
        d = max(d, depth(dd) + 1)
    memo[r] = d
    return d

import sys
sys.setrecursionlimit(200000)
mx = max(((depth(r), r) for r in closure if not built.get(r, False)), default=(0, None))
print("MAX DEPTH", mx[0], mx[1])

est_h = sum(len(w) for w in waves) * 18.0 / 3600.0
print(f"ESTIMATE @18s/file single-threaded: {est_h:.1f} h = {est_h/24:.1f} days")
