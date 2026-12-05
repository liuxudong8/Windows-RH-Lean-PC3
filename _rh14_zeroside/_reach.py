import json, os, re
from collections import deque

B = r"C:\proj2\_rh14_zeroside"
F = json.load(open(os.path.join(B, "_down_fail.json"), encoding="utf-8"))

def mods(m):
    return set(x.replace("/", os.sep) + ".lean"
               for x in re.findall(r"object file '(.*?)\.olean'", m.replace("\\", "/").replace("build/lib/lean/", "@").replace("@", "/")))

# 上面写得绕，改成直接从原文取
def missing(m):
    out = []
    for hit in re.findall(r"object file '(.*?)\.olean' of module", m):
        p = hit.replace("\\", "/")
        if "build/lib/lean/" in p:
            p = p.split("build/lib/lean/")[-1]
        out.append(p.replace("/", os.sep) + ".lean")
    return out

edges = {k: [d for d in missing(v[1]) if d in F] for k, v in F.items()}
has_pre = {k for k, v in edges.items() if v}
roots = [k for k in F if k not in has_pre]

reach = {}
for r in roots:
    seen = {r}; q = deque([r])
    rev = {}
    for a, bs in edges.items():
        for b in bs:
            rev.setdefault(b, []).append(a)
    while q:
        x = q.popleft()
        for y in rev.get(x, []):
            if y not in seen:
                seen.add(y); q.append(y)
    reach[r] = seen - {r}

print("roots:", len(roots))
for r in roots:
    print("  %-64s blocked %d" % (r.split(os.sep)[-1], len(reach[r])))
print()
for k, v in F.items():
    lines = [l.strip() for l in v[1].splitlines() if "error" in l]
    if k in roots:
        print("ROOT", k.split(os.sep)[-1], "rc", v[0], "|", lines[0][:150] if lines else "")
