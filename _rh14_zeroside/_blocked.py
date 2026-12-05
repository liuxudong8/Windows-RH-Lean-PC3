import os, json, sys
from collections import deque

J = json.load(open(r"C:\proj2\_rh14_zeroside\_rowsrc_frontier.json", encoding="utf-8"))
closure = list(J["closure"])
imports = J["imports"]
built = dict(J["built"])

mod_of = lambda rel: rel.replace(os.sep, ".")[:-5]

# reverse edges: dep -> [dependents]
rev = {r: [] for r in closure}
for r, deps in imports.items():
    for m in deps:
        if m == "Mathlib" or m.startswith("Mathlib."):
            continue
        d = m.replace(".", os.sep) + ".lean"
        if d in rev:
            rev[d].append(r)

def subtree_size(start):
    seen = set([start])
    q = deque([start])
    while q:
        x = q.popleft()
        for y in rev.get(x, []):
            if y not in seen:
                seen.add(y); q.append(y)
    return len(seen) - 1

targets = [
    r"Development\AbelianVarietyTheory\Proofs\TwistedOperators\DegreeSingleAdd.lean",
    r"Development\AbelianVarietyTheory\BlockTheory\TwistedDiscreteSeries\MinorOrderedEntries.lean",
    r"Development\AbelianVarietyTheory\Proofs\DivisorProofs\RTensorInjectiveOfPowSmulEqBot.lean",
    r"Development\AbelianVarietyTheory\Proofs\DivisorProofs\WeightSpaceIffIdempotentFixed.lean",
    r"ReciprocityTheory\AnalyticForms\PlurisubharmonicFunctions\PshLap.lean",
]
print("FAILED FILE -> dependents in closure")
tot = 0
for t in targets:
    n = subtree_size(t)
    tot += n
    print(f"  {n:>6}  {t}")

# union
seen = set()
for t in targets:
    seen.add(t)
    q = deque([t])
    while q:
        x = q.popleft()
        for y in rev.get(x, []):
            if y not in seen:
                seen.add(y); q.append(y)
print(f"  UNION of blocked (incl. 3 selves) = {len(seen)} files  ({100*len(seen)/len(closure):.2f}% of closure)")

# direct importers list of each
print("\nDIRECT IMPORTES OF THE 3:")
for t in targets:
    print(" ", t)
    for y in sorted(rev[t])[:8]:
        print("     <-", y)
    if len(rev[t]) > 8:
        print(f"     ... ({len(rev[t])} total)")
