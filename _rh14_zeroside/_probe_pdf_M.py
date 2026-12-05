# -*- coding: utf-8 -*-
"""把 (M) 与 (I.30) 所在页的 words 按坐标打出来，用于核对显示式"""
import sys, pymupdf

PDF = r'C:\proj2\_alpoge\alpoge_rh_cn.pdf'

doc = pymupdf.open(PDF)
print('pages =', doc.page_count)

target = []
for i, page in enumerate(doc):
    t = page.get_text('text')
    if ('I.30' in t) or ('I.26' in t):
        target.append((i, ('I.30' in t), ('I.26' in t)))

print('hit pages (0-based, hasI30, hasI26):')
for x in target:
    print('  ', x)

for i, h30, h26 in target:
    page = doc[i]
    print('\n================ PAGE index %d ================' % i)
    words = page.get_text('words', sort=True)
    # words: x0,y0,x1,y1,text,block,line,word
    rows = {}
    for w in words:
        x0, y0, x1, y1, txt = w[0], w[1], w[2], w[3], w[4]
        key = round(y0 / 3.0)
        rows.setdefault(key, []).append((x0, txt))
    for key in sorted(rows):
        items = sorted(rows[key])
        line = ' | '.join('%.1f:%s' % (x, t) for x, t in items)
        print('y=%6.1f  %s' % (key * 3.0, line))
doc.close()