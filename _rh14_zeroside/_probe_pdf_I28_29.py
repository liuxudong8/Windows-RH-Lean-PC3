# -*- coding: utf-8 -*-
"""裁 (I.28) 与 (I.29)，核对系数与符号"""
import pymupdf

PDF = r'C:\proj2\_alpoge\alpoge_rh_cn.pdf'
doc = pymupdf.open(PDF)
page = doc[14]

for name, clip in [
    ('_pdf_I28.png', (145, 296, 400, 330)),
    ('_pdf_I29.png', (180, 375, 400, 397)),
]:
    pix = page.get_pixmap(matrix=pymupdf.Matrix(9, 9), clip=pymupdf.Rect(*clip))
    out = r'C:\proj2\_rh14_zeroside' + '\\' + name
    pix.save(out)
    print('saved', out, pix.width, 'x', pix.height)
doc.close()