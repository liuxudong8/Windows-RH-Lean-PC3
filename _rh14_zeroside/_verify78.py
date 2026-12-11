# -*- coding: utf-8 -*-
from docx import Document
p = r'C:\proj2\_rh14_zeroside\78_复点怎么读_次数等于类数.docx'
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
for k in ['deg x = h', 'Q(x)', '10¹³⁰', 'polredbest', '0.5356873']:
    print(repr(k), txt.count(k))