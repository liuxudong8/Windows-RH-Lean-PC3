import os, json, subprocess, time, sys

ROOT = r"F:\F\BSD_GRH_RH\RH_14\lean"
SRC  = os.path.join(ROOT, "src")
LIB  = os.path.join(ROOT, ".lake", "build", "lib", "lean")
LEAN = r"C:\Users\shtcl\.elan\toolchains\leanprover--lean4---v4.33.1\bin\lean.exe"
PKGS = ["aesop","batteries","Cli","importGraph","LeanSearchClient","mathlib","plausible","proofwidgets","Qq"]

LEAN_PATH = ";".join(
    [LIB, SRC] + [os.path.join(ROOT, ".lake", "packages", p, ".lake", "build", "lib", "lean") for p in PKGS]
)
ENV = dict(os.environ)
ENV["LEAN_PATH"] = LEAN_PATH

J = json.load(open(r"C:\proj2\_rh14_zeroside\_rowsrc_frontier.json", encoding="utf-8"))
frontier = J["frontier"]

mode = sys.argv[1] if len(sys.argv) > 1 else "sample"
N = int(sys.argv[2]) if len(sys.argv) > 2 else 20

if mode == "sample":
    # stratified: one per distinct 2-level prefix, smallest first
    buckets = {}
    for rel in sorted(frontier, key=lambda r: os.path.getsize(os.path.join(SRC, r))):
        key = os.sep.join(rel.split(os.sep)[:2])
        buckets.setdefault(key, []).append(rel)
    picked = []
    while len(picked) < N:
        progressed = False
        for k in sorted(buckets):
            if buckets[k]:
                picked.append(buckets[k].pop(0))
                progressed = True
                if len(picked) >= N:
                    break
        if not progressed:
            break
elif mode == "every":
    s = sorted(frontier, key=lambda r: os.path.getsize(os.path.join(SRC, r)))
    step = max(1, len(s) // N)
    picked = [s[i * step] for i in range(min(N, len(s) // step))] if s else []
elif mode == "list":
    picked = frontier[:N]
elif mode == "file":
    picked = [l.strip() for l in open(sys.argv[2], encoding="utf-8") if l.strip()]
else:
    picked = sorted(frontier, key=lambda r: os.path.getsize(os.path.join(SRC, r)))[:N]

print(f"MODE={mode} N={len(picked)}")
results = []
t_all = time.time()
for i, rel in enumerate(picked, 1):
    srcp = os.path.join(SRC, rel)
    oup  = os.path.join(LIB, rel[:-5] + ".olean")
    os.makedirs(os.path.dirname(oup), exist_ok=True)
    t0 = time.time()
    r = subprocess.run([LEAN, "-o", oup, srcp], cwd=ROOT, env=ENV,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    dt = time.time() - t0
    ok = (r.returncode == 0)
    ob = os.path.getsize(oup) if os.path.exists(oup) else 0
    err = ""
    if not ok:
        lines = [l for l in (r.stdout + "\n" + r.stderr).splitlines() if "error" in l.lower()]
        err = lines[0][:260] if lines else "(no error line)"
    results.append(dict(rel=rel, ok=ok, secs=round(dt,1), olean=ob, err=err))
    print(f"[{i:>3}/{len(picked)}] {'OK  ' if ok else 'FAIL'} {dt:6.1f}s {ob:>9} {rel}")
    if not ok:
        print(f"        {err}")

print()
dt = time.time() - t_all
okn = sum(1 for r in results if r["ok"])
print(f"=== SUMMARY: {okn}/{len(results)} OK, {len(results)-okn} FAIL, total {dt:.1f}s ({dt/60:.1f} min) ===")
out = r"C:\proj2\_rh14_zeroside\_wave_results.json"
json.dump(results, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("WROTE", out)
