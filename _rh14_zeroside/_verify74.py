import docx
p=r"C:\proj2\_rh14_zeroside\74_61a1复核_K恒定是Waldspurger的内容.docx"
d=docx.Document(p)
txt="\n".join(x.text for x in d.paragraphs)
for t in d.tables:
    for row in t.rows:
        txt+="\n"+" | ".join(c.text for c in row.cells)
keys=["[1, 0, 0, −2, 1]","0.48567365142658262511017135960073785231","3.988821913537878355632649","−8.35","Waldspurger","c₋₁₉","6.1331931483945342109501160460435388216","0.079187731362041943636554519799767450798"]
for k in keys: print(k[:24], k in txt)
print("paras",len(d.paragraphs),"tables",len(d.tables))
t3=d.tables[2]
print("T3 rows",len(t3.rows))
print([c.text for c in t3.rows[1].cells])
print([c.text for c in t3.rows[3].cells])
print([c.text for c in t3.rows[7].cells])
