import os, re, sys

root = r"F:\F\BSD_GRH_RH\RH_14\lean\src"
targets = [
    r"Formalism\PeriodIntegrals\OrbitalBoundsConclusion\PrimesDyadicRS.lean",
    r"Formalism\PeriodIntegrals\PrimesDyadicRS.lean",
    r"Formalism\PeriodIntegrals\UnitaryGroupMassFormula\DyadicPrimeIntervals\ClaimOfTwo.lean",
    r"Formalism\PeriodIntegrals\UnitaryGroupMassFormula\DyadicPrimeIntervals\RealIneq.lean",
    r"Formalism\PeriodIntegrals\UnitaryGroupMassFormula\DyadicPrimeIntervals\SmallNaturalNumbersBound.lean",
]

def path_of(mod):
    return os.path.join(root, mod.replace(".", os.sep) + ".lean")

seen = set()
total = 0
ext = set()
stack = list(targets)
while stack:
    rel = stack.pop()
    if rel in seen:
        continue
    seen.add(rel)
    p = os.path.join(root, rel)
    if not os.path.exists(p):
        print("MISSING", rel)
        continue
    total += os.path.getsize(p)
    head = []
    with open(p, encoding="utf-8") as f:
        for line in f:
            if line.startswith("import "):
                head.append(line.strip())
            elif line.startswith("theorem ") or line.startswith("def ") or line.startswith("noncomputable") or line.startswith("namespace") or line.startswith("section") or line.startswith("open"):
                continue
            elif line.strip() == "":
                continue
            else:
                break
    for h in head:
        mod = h.split()[1]
        if mod.startswith("Mathlib") or mod == "Mathlib":
            continue
        ext.add(mod)
        stack.append(mod.replace(".", os.sep) + ".lean")

print("FILES", len(seen), "BYTES", total)
print("SORTED BY SIZE:")
for rel in sorted(seen, key=lambda r: -os.path.getsize(os.path.join(root, r))):
    print(f"  {os.path.getsize(os.path.join(root, rel)):>8}  {rel}")
