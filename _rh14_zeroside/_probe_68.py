# -*- coding: utf-8 -*-
from docx import Document
p = r'C:\proj2\_rh14_zeroside\68_周期作为单位_L比Omega与SHA的定位.docx'
d = Document(p)
for ti, t in enumerate(d.tables):
    print('=== table %d  rows=%d cols=%d' % (ti, len(t.rows), len(t.columns)))
    for ri, row in enumerate(t.rows):
        print('  r%d | %s' % (ri, ' | '.join(c.text.strip() for c in row.cells)))
print()
for i, par in enumerate(d.paragraphs):
    tx = par.text.strip()
    if any(k in tx for k in ['−8', '-8', '反解出', 'SHA']):
        print('P%d: %s' % (i, tx[:200]))