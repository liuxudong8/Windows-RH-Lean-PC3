import docx
p=r"C:\proj2\_rh14_zeroside\75_cdelta的分布_不是只有1和2.docx"
d=docx.Document(p)
txt="\n".join(x.text for x in d.paragraphs)
for t in d.tables:
    for row in t.rows:
        txt+="\n"+" | ".join(c.text for c in row.cells)
for k in ["c_Δ","−163","49","7","−19","Waldspurger","X₀(43)"]:
    print(k, k in txt)
print("paras",len(d.paragraphs),"tables",len(d.tables))
t1=d.tables[0]
print(len(t1.rows), [c.text for c in t1.rows[11-4].cells])
