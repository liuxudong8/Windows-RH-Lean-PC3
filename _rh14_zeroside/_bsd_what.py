import os, re, subprocess

SRC = r"F:\F\BSD_GRH_RH\RH_14\lean\src"
PROJ = r"F:\F\BSD_GRH_RH\RH_14"
CP = r"C:\proj2"

def grep(pattern, limit=8, label=""):
    rx = re.compile(pattern)
    out = []
    for dirpath, _, files in os.walk(SRC):
        for fn in files:
            if not fn.endswith(".lean"):
                continue
            p = os.path.join(dirpath, fn)
            try:
                for i, line in enumerate(open(p, encoding="utf-8", errors="ignore")):
                    if rx.search(line):
                        out.append("%s:%d: %s" % (os.path.relpath(p, SRC), i + 1, line.strip()[:150]))
                        if len(out) >= limit:
                            return out
            except Exception:
                pass
    return out

for pat, lab in [(r"\bdef Sha\b|\babbrev Sha\b|\bSha\s*:\s*", "Sha 定义"),
                 (r"\bdef LFunction\b|\babbrev LFunction\b|\bstructure LFunction\b", "LFunction 定义"),
                 (r"\bdef Tamagawa\b|\bTamagawaNumber\b", "Tamagawa 定义"),
                 (r"\bdef Regulator\b|\bdef regulator\b", "regulator 定义"),
                 (r"\bdef rootNumber\b|\brootNumberOf\b", "rootNumber 定义")]:
    print("=== " + lab)
    for l in grep(pat, 6, lab):
        print("   ", l)
    print()

print("=== F:\\F\\BSD_GRH_RH\\RH_14 顶层 ===")
for n in sorted(os.listdir(PROJ))[:40]:
    p = os.path.join(PROJ, n)
    print("   ", n, "DIR" if os.path.isdir(p) else "file")

print("=== C:\\proj2 顶层 ===")
for n in sorted(os.listdir(CP))[:40]:
    p = os.path.join(CP, n)
    print("   ", n, "DIR" if os.path.isdir(p) else "file")
