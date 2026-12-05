# -*- coding: utf-8 -*-
"""裁出 (I.30) 显示式，放大 8 倍存图，供人眼核对"""
import pymupdf

PDF = r'C:\proj2\_alpoge\alpoge_rh_cn.pdf'
OUT = r'C:\proj2\_rh14_zeroside\_pdf_I30.png'

doc = pymupdf.open(PDF)
page = doc[14]
clip = pymupdf.Rect(140, 496, 460, 532)
pix = page.get_pixmap(matrix=pymupdf.Matrix(8, 8), clip=clip)
pix.save(OUT)
print('saved', OUT, pix.width, 'x', pix.height)

# 同时把 m,k,n 那一段也裁出来
clip2 = pymupdf.Rect(180, 476, 320, 492)
pix2 = page.get_pixmap(matrix=pymupdf.Matrix(8, 8), clip=clip2)
OUT2 = r'C:\proj2\_rh14_zeroside\_pdf_mkn.png'
pix2.save(OUT2)
print('saved', OUT2, pix2.width, 'x', pix2.height)
doc.close()