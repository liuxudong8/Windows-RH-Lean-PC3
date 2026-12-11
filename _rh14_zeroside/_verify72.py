# -*- coding: utf-8 -*-
from docx import Document

d = Document(r'C:\proj2\_rh14_zeroside\72_RH线结案_三条链审计.docx')
print('paras', len(d.paragraphs), 'tables', len(d.tables))
for i, t in enumerate(d.tables):
    print('table', i, 'rows', len(t.rows), 'cols', len(t.columns))
    print('  header:', [c.text for c in t.rows[0].cells])
text = '\n'.join(p.text for p in d.paragraphs)
for key in ['88 log b + 44', 'log b ≥ 89', 'anyGeometry', 'Linnik', '5.452729672681734',
            '1 − l⁻²⁵', 'x⁹⁹', 'grind (splits := 99)']:
    print(key, '->', key in text)