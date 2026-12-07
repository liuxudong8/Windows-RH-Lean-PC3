# -*- coding: utf-8 -*-
"""73：探测 52/53 号段落结构，定位插入点"""
import sys
from docx import Document

for path in [
    r'C:\proj2\_rh14_zeroside\52_t平面围道与矩支撑闭环.docx',
    r'C:\proj2\_rh14_zeroside\53_两堵墙的分工.docx',
]:
    print('=' * 70)
    print(path)
    d = Document(path)
    print('paras:', len(d.paragraphs), 'tables:', len(d.tables))
    for i, p in enumerate(d.paragraphs):
        t = p.text.strip()
        st = p.style.name if p.style is not None else '?'
        rs = p.runs
        fn = rs[0].font.name if rs else None
        fs = rs[0].font.size.pt if (rs and rs[0].font.size) else None
        flag = 'H' if st.startswith('Heading') or st == 'Title' else ' '
        print('%3d %s [%-10s] %s| %s' % (i, flag, st, ('%.1f' % fs) if fs else '-', t[:46]))