# -*- coding: utf-8 -*-
"""89 号：判 1404 行矛盾在哪一侧 —— 直接算扭曲线极小模型的实周期"""
import os, glob, re, random
from collections import Counter
B = r'C:\proj2\_rh14_zeroside'

def tag_of(fn):
    b = os.path.basename(fn)
    if '_c8843' in b: return '43'
    if '_c8889' in b: return '89'
    if re.match(r'_c88_', b): return '37'
    m = re.search(r'_c89[bc]?(\d\d)_', b)
    return m.group(1) if m else None

D, S = {}, {}
for fn in glob.glob(os.path.join(B, '_c88*_all.res')):
    t = tag_of(fn)
    for line in open(fn, encoding='utf-8', errors='ignore'):
        q = line.strip().split('|')
        if len(q) >= 5:
            try: D[(t, int(q[0]))] = (int(q[1]), int(q[2]), int(q[3]))   # c,tam,m
            except: pass
for fn in glob.glob(os.path.join(B, '_c89b??_*.res')):
    t = tag_of(fn)
    for line in open(fn, encoding='utf-8', errors='ignore'):
        q = line.strip().split('|')
        if len(q) >= 3:
            try: S[(t, int(q[0]))] = int(q[2])
            except: pass

groups = {'A_s0_even': [], 'B_s0_odd': [], 'C_s2_even': []}
for k, v in D.items():
    if k not in S or v[2] == 0: continue
    s = S[k]; even = (v[2] % 2 == 0)
    key = 'C_s2_even' if s == 2 else ('A_s0_even' if even else 'B_s0_odd')
    groups[key].append((k[0], k[1], v[2]))

random.seed(7)
sel = []
for g, lst in groups.items():
    random.shuffle(lst)
    sel += [(g,) + x for x in lst[:12]]
print('sample', Counter(x[0] for x in sel))

Om = {'37': 5.9869172924639192596640199589050163556,
      '43': 5.4686895299675838243793677193895219940,
      '89': 5.5526265645768008704998067495123865662}
E = {'37': '[0,0,1,-1,0]', '43': '[0,1,1,0,0]', '89': '[1,-2,0,0,1]'}

lines = ["default(parisize,400000000);", "default(parisizemax,1500000000);",
         "E37=ellinit([0,0,1,-1,0]);", "E43=ellinit([0,1,1,0,0]);", "E89=ellinit([1,-2,0,0,1]);"]
for g, t, d, m in sel:
    lines.append('T=ellminimalmodel(ellinit(elltwist(E%s,%d))); print("%s|%s|%d|%d|",T.omega[1],"|",getlocalbitprec());' % (t, d, g, t, d, m))
lines += ["quit;"]
open(B + r'\_probe89e.gp', 'w', encoding='utf-8').write("\n".join(lines) + "\n")

import math
print('%-12s %4s %8s %6s %10s' % ('group', 'curve', 'd', 'm', 'om*sqrt|d|/Om'))
out = os.popen(r'& "%s" -q -f "%s"' % (r'C:\Program Files (x86)\Pari64-2-19-1\gp.exe', B + r'\_probe89e.gp')).read()