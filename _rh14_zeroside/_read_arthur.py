# -*- coding: utf-8 -*-
import re
from pathlib import Path

import pymupdf

SRC = Path(r"D:\F\有名公司同事文档\刘旭东文集\3new\关于引力的思考和黎曼猜想\Arthur 迹公式\Arthur 迹公式\修改版\基于Arthur稳定迹谱对偶论证10_K-GRH正文修改版2.pdf")
OUT = Path(r"C:\proj2\_rh14_zeroside\_arthur_full.txt")

with pymupdf.open(str(SRC)) as doc:
    print("PAGES:", doc.page_count)
    print("META:", doc.metadata)
    pages = []
    for i, page in enumerate(doc, start=1):
        t = page.get_text("text", sort=True)
        pages.append("[PAGE %d]\n%s" % (i, t))

full = "\n".join(pages)
OUT.write_text(full, encoding="utf-8", newline="\n")
print("CHARS:", len(full))
print("TOFILE:", OUT)

# hits for the 1/4 + r^2 motif
pat = re.compile(r"(1/4|1／4|¼|\b1\s*/\s*4\b|r\^?2|r²|四分之一)")
hits = 0
for i, page in enumerate(pages, start=1):
    for line in page.split("\n"):
        s = line.strip()
        if pat.search(s) and len(s) > 2:
            hits += 1
            if hits <= 80:
                print("P%s | %s" % (i, s[:160]))
print("HITS:", hits)
