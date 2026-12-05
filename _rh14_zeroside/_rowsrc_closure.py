import os, sys

root = r"F:\F\BSD_GRH_RH\RH_14\lean\src"
targets = [
    r"Development\AutomorphicArithmetic\Foundations\GaloisRepresentations\IntegralStructures\RowSrc.lean",
]

def path_of(rel):
    return os.path.join(root, rel)

seen = set()
total = 0
missing = []
ext = set()
stack = list(targets)
while stack:
    rel = stack.pop()
    if rel in seen:
        continue
    seen.add(rel)
    p = path_of(rel)
    if not os.path.exists(p):
        missing.append(rel)
        continue
    total += os.path.getsize(p)
    head = []
    with open(p, encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s:
                continue
            if s.startswith("import "):
                head.append(s)
            elif s.startswith("--"):
                continue
            elif s.startswith("theorem ") or s.startswith("def ") or s.startswith("lemma ") \
                 or s.startswith("noncomputable") or s.startswith("namespace") \
                 or s.startswith("section") or s.startswith("open") or s.startswith("end") \
                 or s.startswith("instance") or s.startswith("structure") \
                 or s.startswith("abbrev") or s.startswith("class"):
                continue
            else:
                break
    for h in head:
        mod = h.split()[1]
        if mod == "Mathlib" or mod.startswith("Mathlib."):
            continue
        ext.add(mod)
        stack.append(mod.replace(".", os.sep) + ".lean")

print("TARGET FILES", len(seen))
print("TOTAL BYTES", total)
print("MISSING", len(missing))
for m in missing:
    print("  MISSING", m)
print("MATHLIB-EXTERNAL IMPORTS (non-Mathlib top-level):")
for m in sorted(ext):
    print("  ", m)
print("SORTED BY SIZE:")
for rel in sorted(seen, key=lambda r: -os.path.getsize(path_of(r))):
    print(f"  {os.path.getsize(path_of(rel)):>9}  {rel}")
