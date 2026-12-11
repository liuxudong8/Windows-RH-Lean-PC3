# -*- coding: utf-8 -*-
from docx import Document

d = Document(r'C:\proj2\_rh14_zeroside\73_43a1的GZ显式比例.docx')
print('T0:', [c.text for r in d.tables[0].rows for c in r.cells][:8])
print('T2:', [c.text for r in d.tables[2].rows for c in r.cells])