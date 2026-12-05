import os, subprocess, time, sys

ROOT = r"F:\F\BSD_GRH_RH\RH_14\lean"
SRC = os.path.join(ROOT, "src")
LEAN = r"C:\Users\shtcl\.elan\toolchains\leanprover--lean4---v4.33.1\bin\lean.exe"

paths = [SRC, os.path.join(ROOT, r".lake\build\lib\lean")]
for p in ["aesop", "batteries", "Cli", "importGraph", "LeanSearchClient",
          "mathlib", "plausible", "proofwidgets", "Qq"]:
    paths.append(os.path.join(ROOT, r".lake\packages", p, r".lake\build\lib\lean"))
env = dict(os.environ)
env["LEAN_PATH"] = ";".join(paths)

GOAL = r"Formalism\PeriodIntegrals\OrbitalBoundsConclusion\PrimesDyadicRS.lean"

def leanpath_of(mod):
    return os.path.join(SRC, mod.replace(".", os.sep) + ".lean")

# 抓 import 图
imports = {}
stack = [GOAL]
while stack:
    rel = stack.pop()
    if rel in imports:
        continue
    full = os.path.join(SRC, rel)
    if not os.path.exists(full):
        print("MISSING", rel)
        imports[rel] = []
        continue
    mods = []
    with open(full, encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if s.startswith("import "):
                m = s.split()[1]
                if not m.startswith("Mathlib"):
                    mods.append(m)
            elif s == "":
                continue
            else:
                break
    imports[rel] = mods
    for m in mods:
        stack.append(m.replace(".", os.sep) + ".lean")

# 拓扑排序
order = []
state = {}
def dfs(rel):
    st = state.get(rel, 0)
    if st == 2:
        return
    if st == 1:
        return
    state[rel] = 1
    for m in imports.get(rel, []):
        dfs(m.replace(".", os.sep) + ".lean")
    state[rel] = 2
    order.append(rel)

dfs(GOAL)

print("ORDER (%d files):" % len(order))
for i, r in enumerate(order, 1):
    print(" %2d  %s" % (i, r))

results = []
for i, rel in enumerate(order, 1):
    full = os.path.join(SRC, rel)
    olean = os.path.splitext(full)[0] + ".olean"
    if os.path.exists(olean) and os.path.getmtime(olean) >= os.path.getmtime(full):
        results.append((rel, 0, 0.0, os.path.getsize(olean), "skip"))
        print("[%2d/%d] SKIP %s" % (i, len(order), os.path.basename(rel)))
        continue
    t0 = time.time()
    cp = subprocess.run([LEAN, "-o", olean, full], cwd=ROOT, env=env,
                        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    dt = time.time() - t0
    sz = os.path.getsize(olean) if os.path.exists(olean) else 0
    results.append((rel, cp.returncode, dt, sz, "built"))
    print("[%2d/%d] exit=%d %5.1fs olean=%d %s" % (i, len(order), cp.returncode, dt, sz, os.path.basename(rel)))
    if cp.returncode != 0:
        print(cp.stdout[:4000])
        print("ABORT at", rel)
        sys.exit(1)

print("\n=== ALL OK ===")
tot = sum(r[3] for r in results if r[1] == 0)
print("total olean bytes:", tot)
print("total time: %.1f s" % sum(r[2] for r in results))
