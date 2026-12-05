import os, sys, json

root = r"F:\F\BSD_GRH_RH\RH_14\lean\src"
lib  = r"F:\F\BSD_GRH_RH\RH_14\lean\.lake\build\lib\lean"
targets = [
    r"Development\AutomorphicArithmetic\Foundations\GaloisRepresentations\IntegralStructures\RowSrc.lean",
]

def src(rel):  return os.path.join(root, rel)
def ole(rel):  return os.path.join(lib, rel[:-5] + ".olean")

closure = set()
imports = {}
stack = list(targets)
while stack:
    rel = stack.pop()
    if rel in closure:
        continue
    p = src(rel)
    if not os.path.exists(p):
        continue
    closure.add(rel)
    deps = []
    with open(p, encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("--"):
                continue
            if s.startswith("import "):
                deps.append(s.split()[1])
                continue
            if s.startswith(("theorem ","def ","lemma ","noncomputable","namespace","section","open","end","instance","structure","abbrev","class","variable","local","attribute","@[")):
                continue
            break
    imports[rel] = deps
    for m in deps:
        if m == "Mathlib" or m.startswith("Mathlib."):
            continue
        stack.append(m.replace(".", os.sep) + ".lean")

built = {}
for rel in closure:
    built[rel] = os.path.exists(ole(rel))

n_built = sum(1 for v in built.values() if v)
print("CLOSURE FILES", len(closure))
print("BUILT (olean present)", n_built)
print()
print("=== BUILT ISLANDS ===")
for rel in sorted([r for r in closure if built[r]], key=lambda r: -os.path.getsize(ole(r))):
    print(f"  {os.path.getsize(ole(rel)):>9}  {rel}")

# frontier: unbuilt, all internal deps built (or outside closure)
def internal_dep_rels(rel):
    out = []
    for m in imports[rel]:
        if m == "Mathlib" or m.startswith("Mathlib."):
            continue
        d = m.replace(".", os.sep) + ".lean"
        if d in closure:
            out.append(d)
    return out

frontier = []
blocked_by_missing_file = 0
for rel in closure:
    if built[rel]:
        continue
    deps = internal_dep_rels(rel)
    if all(built[d] for d in deps):
        frontier.append(rel)

print()
print("=== FRONTIER (unbuilt, all deps built) :", len(frontier), "===")
for rel in sorted(frontier, key=lambda r: os.path.getsize(src(r))):
    print(f"  {os.path.getsize(src(rel)):>8}  {rel}")

with open(r"C:\proj2\_rh14_zeroside\_rowsrc_frontier.json", "w", encoding="utf-8") as f:
    json.dump({"closure": sorted(closure), "built": built, "imports": imports, "frontier": frontier}, f, ensure_ascii=False, indent=0)
print("\nWROTE _rowsrc_frontier.json")
