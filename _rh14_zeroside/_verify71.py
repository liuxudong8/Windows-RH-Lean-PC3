from docx import Document
d = Document(r'C:\proj2\_rh14_zeroside\71_p进赋值_四个素数.docx')
print('paras', len(d.paragraphs), 'tables', len(d.tables))
for p in d.paragraphs[:6]:
    if p.text.strip():
        print(repr(p.text[:60]))
t = d.tables[0]
print('rows', len(t.rows), 'cols', len(t.columns))
for r in t.rows:
    print(' | '.join(c.text for c in r.cells))
