import json, re

F = json.load(open(r"C:\proj2\_rh14_zeroside\_down_fail.json", encoding="utf-8"))

root_bad, cascade = {}, {}
for k, v in F.items():
    msg = v[1]
    if "object file" in msg and "does not exist" in msg:
        cascade[k] = msg
    else:
        root_bad[k] = msg

print("total fail:", len(F), " root:", len(root_bad), " cascade:", len(cascade))
print()
print("=== ROOT (非缺失 olean) ===")
for k, m in sorted(root_bad.items()):
    lines = [l for l in m.splitlines() if "error" in l]
    print("--", k, "rc", F[k][0], "n_err", len(lines))
    for l in lines[:3]:
        print("    ", l.strip()[:180])
print()
print("=== 是否提及 straighten / DegreeSingleAdd ===")
hit = [k for k, v in F.items() if ("straighten" in v[1] or "DegreeSingleAdd" in v[1])]
print("mentions:", hit if hit else "NONE")
print()
print("=== SchurIrreducible 的失败原因 ===")
for k in F:
    if k.endswith("SchurIrreducible.lean"):
        print(k, "rc", F[k][0])
        print(F[k][1][:500])
