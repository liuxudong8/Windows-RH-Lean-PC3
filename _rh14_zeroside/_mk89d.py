# -*- coding: utf-8 -*-
import re
B = r'C:\proj2\_rh14_zeroside'
rows = []
for line in open(B + r'\_c88_all.res', encoding='utf-8', errors='ignore'):
    p = line.strip().split('|')
    if len(p) < 4: continue
    try:
        d = int(p[0]); c = int(p[1])
    except: continue
    if c % 4 == 2:          # v2(#Sha)=2
        rows.append((d, c))
print('v2=2 rows:', len(rows))
sel = rows[:6] + rows[len(rows)//2:len(rows)//2+6] + rows[-6:]
lines = ["default(parisize,600000000);", "default(parisizemax,2000000000);",
         "E=ellinit([0,0,1,-1,0]); NC=37;"]
for d, c in sel:
    lines.append('T=ellminimalmodel(ellinit(elltwist(E,%d))); R0=ellrank(T,0); R1=ellrank(T,1); R2=ellrank(T,2); print(%d,"|",R0[1],"|",R1[1],"|",R2[1],"|",R2[2],"|",R2[3]);' % (d, d))
lines += ["quit;"]
open(B + r'\_probe89c.gp', 'w', encoding='utf-8').write("\n".join(lines) + "\n")
print('probe written, n=', len(sel))