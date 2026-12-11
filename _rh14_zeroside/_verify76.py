import docx
p=r"C:\proj2\_rh14_zeroside\76_模符号_163的Heegner点就是7P.docx"
d=docx.Document(p)
txt="\n".join(x.text for x in d.paragraphs)
for t in d.tables:
    for row in t.rows:
        txt+="\n"+" | ".join(c.text for c in row.cells)
for k in ["(21, −99)","3.0780088472868948","(−1, −1)","(−3 + √−163) / (2·43)"]:
    print(k, k in txt)
print("paras",len(d.paragraphs),"tables",len(d.tables))
