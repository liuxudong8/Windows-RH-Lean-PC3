# -*- coding: utf-8 -*-
"""整页渲染 page 13（印刷页 14），核对 (M) 及其预算式"""
import pymupdf

PDF = r'C:\proj2\_alpoge\alpoge_rh_cn.pdf'
doc = pymupdf.open(PDF)
page = doc[13]

pix = page.get_pixmap(matrix=pymupdf.Matrix(2.6, 2.6))
out = r'C:\proj2\_rh14_zeroside\_pdf_p14.png'
pix.save(out)
print('saved', out, pix.width, 'x', pix.height)

# 顺便把 (M) 那一带的 words 也打一遍，便于定位
words = page.get_text('words', sort=True)
rows = {}
for w in words:
    rows.setdefault(round(w[1] / 3.0), []).append((round(w[0], 1), w[4]))
for k in sorted(rows):
    y = k * 3.0
    if 300 <= y <= 560:
        print('y=%6.1f  %s' % (y, ' | '.join('%s@%.0f' % (t, x) for x, t in sorted(rows[k]))))
doc.close()