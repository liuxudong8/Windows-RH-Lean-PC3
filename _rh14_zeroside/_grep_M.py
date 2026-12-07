import glob, os
from docx import Document

dirs = [r"C:\Users\shtcl\Doubao\chats\2026-10-16\document\d1",
        r"C:\Users\shtcl\Doubao\chats\2026-10-16\document\d1\en",
        r"C:\proj2\_rh14_zeroside"]
keys = ["(M)", "\uff08M\uff09", "M\u5047\u8bbe", "\u5047\u8bbe M", "\u524d\u63d0 (M)"]

for d in dirs:
    if not os.path.isdir(d):
        continue
    for f in sorted(glob.glob(os.path.join(d, "*.docx"))):
        try:
            doc = Document(f)
        except Exception:
            continue
        hits = []
        for i, p in enumerate(doc.paragraphs):
            t = p.text
            for k in keys:
                if k in t:
                    hits.append((i, t.strip()[:400]))
                    break
        if hits:
            print("=" * 20)
            print(os.path.basename(f))
            for i, t in hits[:8]:
                print("  [%d] %s" % (i, t))