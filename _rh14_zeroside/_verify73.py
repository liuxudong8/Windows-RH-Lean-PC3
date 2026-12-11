# -*- coding: utf-8 -*-
from docx import Document

d = Document(r'C:\proj2\_rh14_zeroside\73_43a1的GZ显式比例.docx')
print('paras', len(d.paragraphs), 'tables', len(d.tables))
for i, t in enumerate(d.tables):
    print('table', i, 'rows', len(t.rows), 'cols', len(t.columns))
    print('  header:', [c.text for c in t.rows[0].cells])
text = '\n'.join(p.text for p in d.paragraphs)
for key in ['0.34352397461847823061807116392173744280',
            '5.452729672681734386',
            '5.4686895299675838',
            '[1, 1, 0',
            'I₁',
            '0.99708',
            'Cassels']:
    print(key, '->', key in text)