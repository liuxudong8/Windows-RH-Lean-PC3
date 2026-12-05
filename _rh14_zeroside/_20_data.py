import json, os, re

B = r"C:\proj2\_rh14_zeroside"
F = json.load(open(os.path.join(B, "_down_fail.json"), encoding="utf-8"))

def lines_of(k):
    return [l.strip() for l in F[k][1].splitlines() if "error" in l and l.strip()]

def missing_first(m):
    hit = re.search(r"object file '(.*?)\.olean' of module (.*?) does not exist", m)
    if not hit: return None, None
    p = hit.group(1).replace("\\", "/").split("build/lib/lean/")[-1]
    return p, hit.group(2)

roots = [k for k in F if k.endswith("NegOneNeOneUnitsZmodFour.lean") or
         (k.endswith("Statement.lean") and "GaloisCohomology" in k) or
         k.endswith("DataLevel.lean")]

print("=== 3 ROOTS ===")
for k in roots:
    print("FILE:", os.path.join("src", k))
    for l in lines_of(k):
        print("   ", l[:230])
    print()

casc = [k for k in F if k not in roots]
print("cascade count:", len(casc))

PN = "\u3000"
rows = []
for i, k in enumerate(sorted(casc, key=lambda x: x), 1):
    mod, name = missing_first(F[k][1])
    rows.append("| %d | `%s` | `%s` |" % (i, os.path.join("src", k).replace("\\", "/").split("/")[-1], (name or "?")))

open(os.path.join(B, "_20_appendix.md"), "w", encoding="utf-8").write("\n".join(rows))
print("appendix rows:", len(rows))
