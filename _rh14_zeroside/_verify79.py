# -*- coding: utf-8 -*-
from docx import Document
p = r'C:\proj2\_rh14_zeroside\79_89a1_次数与倍数同时成立.docx'
d = Document(p)
print('paras', len(d.paragraphs), 'tables', len(d.tables))
for i, t in enumerate(d.tables):
    print('table', i + 1, 'rows', len(t.rows), 'cols', len(t.columns))
    for r in t.rows:
        print('   |', ' | '.join(c.text for c in r.cells))
print('--- headings ---')
for pa in d.paragraphs:
    if pa.style.name.startswith('Heading'):
        print(pa.style.name, '::', pa.text)
txt = '\n'.join(pa.text for pa in d.paragraphs)
print('total chars', len(txt))
for k in ['u = 2', '10/10', '3.6×10', '2h']:
    print(repr(k), txt.count(k))