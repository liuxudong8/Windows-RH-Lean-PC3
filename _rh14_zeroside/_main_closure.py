import os, sys

ROOT = r"F:\F\BSD_GRH_RH\RH_14\lean"
SRC = os.path.join(ROOT, "src")

GOAL = "Main.lean"

def head_imports(full):
    mods = []
    with open(full, encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if s.startswith("import "):
                mods.append(s.split()[1])
            elif s == "":
                continue
            else:
                break
    return mods

seen = set()
missing = []
stack = [GOAL]
depth = {GOAL: 0}

while stack:
    rel = stack.pop()
    if rel in seen:
        continue
    seen.add(rel)
    full = os.path.join(SRC, rel)
    if not os.path.exists(full):
        missing.append(rel)
        continue
    for m in head_imports(full):
        if m == "Mathlib" or m.startswith("Mathlib."):
            continue
        child = m.replace(".", os.sep) + ".lean"
        if child not in seen:
            depth.setdefault(child, depth.get(rel, 0) + 1)
            stack.append(child)

total = 0
for rel in seen:
    p = os.path.join(SRC, rel)
    if os.path.exists(p):
        total += os.path.getsize(p)

print("closure files (lib-internal):", len(seen))
print("closure bytes:", total)
print("missing:", len(missing))
for m in missing[:20]:
    print("  MISSING", m)

with open(r"C:\proj2\_rh14_zeroside\_main_closure.txt", "w", encoding="utf-8") as f:
    for rel in sorted(seen):
        f.write(rel.replace(os.sep, "/") + "\n")
print("written to _main_closure.txt")
