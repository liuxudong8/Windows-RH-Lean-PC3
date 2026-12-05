import json, os

B = r"C:\proj2\_rh14_zeroside"
F = json.load(open(os.path.join(B, "_down_fail.json"), encoding="utf-8"))

def is_cascade(m):
    return ("object file" in m) and ("does not exist" in m)

roots = {k: v for k, v in F.items() if not is_cascade(v[1])}
casc = {k: v for k, v in F.items() if is_cascade(v[1])}

# 每个 cascade 直接缺哪个模块
def missing_mod(m):
    i = m.find("object file '")
    if i < 0: return "?"
    j = m.find(".olean'", i)
    p = m[i+13:j]
    return p.replace("\\", "/").split("build/lib/lean/")[-1]

# 归属：沿缺失链回溯到某个根
byroot = {k: [] for k in roots}
unattributed = {}
for c in casc:
    cur, hops = c, 0
    chain = [c]
    mm = missing_mod(F[c][1])
    while True:
        rel = mm.replace("/", os.sep) + ".lean"
        if rel in roots:
            byroot[rel].append(c)
            break
        if rel in casc and hops < 40:
            chain.append(rel)
            cur = rel
            mm = missing_mod(F[rel][1])
            hops += 1
            continue
        unattributed[c] = (chain, mm)
        break

print("roots:", len(roots), "cascade:", len(casc))
for r in roots:
    print("  ROOT %-70s <- %d cascade" % (r, len(byroot[r])))
print("unattributed:", len(unattributed))
for k, v in list(unattributed.items())[:10]:
    print("   ", k, "->", v[1])

json.dump({"roots": {k: {"rc": F[k][0], "msg": F[k][1], "n": len(byroot[k]),
                          "casc": sorted(x[0] for x in byroot[k])} for k in roots},
           "cascade_all": sorted(casc)}, open(os.path.join(B, "_down_attr.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("wrote _down_attr.json")
