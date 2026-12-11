# -*- coding: utf-8 -*-
from docx import Document
p = r'C:\proj2\_rh14_zeroside\77_c与点的倍数之间只差一个单位因子.docx'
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
print('--- key strings ---')
txt = '\n'.join(pa.text for pa in d.paragraphs)
for k in ['m = u·c', '−P', '0.99707', '5.45270', '3P′', '撤回', 'ε']:
    print(repr(k), txt.count(k))
print('total chars', len(txt))