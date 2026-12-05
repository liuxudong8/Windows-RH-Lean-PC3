import json, os

B = r"C:\proj2\_rh14_zeroside"
F = json.load(open(os.path.join(B, "_down_fail.json"), encoding="utf-8"))
J = json.load(open(os.path.join(B, "_rowsrc_frontier.json"), encoding="utf-8"))
closure = set(J["closure"])

def is_cascade(m): return ("object file" in m) and ("does not exist" in m)

def missing_mod(m):
    i = m.find("object file '"); j = m.find(".olean'", i)
    return m[i+13:j].replace("\\", "/").split("build/lib/lean/")[-1]

casc = {k: v for k, v in F.items() if is_cascade(v[1])}
notinplan = {}
for c, v in casc.items():
    mm = missing_mod(v[1])
    rel = mm.replace("/", os.sep) + ".lean"
    inc = rel in closure
    notinplan[c] = (mm, inc)

inplanmiss = [c for c, (m, inc) in notinplan.items() if inc]
outside = [c for c, (m, inc) in notinplan.items() if not inc]
print("cascade total:", len(casc))
print("  缺的是闭包内但没排进计划的:", len(inplanmiss))
print("  缺的根本不在闭包（说明 import 边漏了/模块名与路径不符）:", len(outside))
for c in outside[:12]:
    print("   ", c, "->", notinplan[c][0])
