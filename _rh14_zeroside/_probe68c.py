from docx import Document
p = r"C:\proj2\_rh14_zeroside\68_周期作为单位_L比Omega与SHA的定位.docx"
d = Document(p)
for i, para in enumerate(d.paragraphs):
    t = para.text.strip()
    if any(k in t for k in ["-19","\u221219","8x","19x","Tamagawa","SHA","\u03a9","Omega"]):
        print(i, "|", t[:220])
print("=== TABLES ===")
for ti, tb in enumerate(d.tables):
    print("T", ti, len(tb.rows), "x", len(tb.columns))
    for r in tb.rows:
        print(" | ".join(c.text.strip() for c in r.cells))
