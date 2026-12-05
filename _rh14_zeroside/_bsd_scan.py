import os, re, json
from collections import defaultdict

SRC = r"F:\F\BSD_GRH_RH\RH_14\lean\src"
KW = ["BirchSwinnertonDyer", "Birch", "Swinnerton", "TateShafarevich", "Sha ",
      "Selmer", "GrossZagier", "Gross", "Kolyvagin", "Heegner", "analyticRank",
      "MordellWeil", "HasseWeil", "BSD", "Regulator", "regulator", "Tamagawa",
      "rootNumber", "LFunction", "EllipticCurve", "weakBS", "rank0", "rankEqOne"]

hits = defaultdict(list)
cnt = defaultdict(int)

for dirpath, _, files in os.walk(SRC):
    for fn in files:
        if not fn.endswith(".lean"):
            continue
        p = os.path.join(dirpath, fn)
        try:
            t = open(p, encoding="utf-8", errors="ignore").read()
        except Exception:
            continue
        for k in KW:
            c = t.count(k)
            if c:
                cnt[k] += c
                if len(hits[k]) < 6:
                    hits[k].append(os.path.relpath(p, SRC))

for k in KW:
    print("%-22s %6d occurrences  files-sampled=%d" % (k, cnt[k], len(hits[k])))
print()
for k in KW:
    if cnt[k] and k in ("BirchSwinnertonDyer", "TateShafarevich", "Selmer", "GrossZagier",
                        "Kolyvagin", "Heegner", "analyticRank", "MordellWeil", "HasseWeil", "BSD"):
        print("==", k)
        for p in hits[k]:
            print("   ", p)
