import docx
d=docx.Document(r"C:\proj2\_rh14_zeroside\60_twisted_L的定值与常数K.docx")
for i,p in enumerate(d.paragraphs):
    t=p.text.strip()
    if t: print(i,"|",t)
