# -*- coding: utf-8 -*-
"""90 号探针：用 ell2cover 给 Sel2 第三种意见。先用 s=2 组标定。"""
import os, glob, re, random, subprocess
from collections import Counter
B = r'C:\proj2\_rh14_zeroside'
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from pari_gp import find_gp as _find_gp
GP = _find_gp()

def tag_of(fn):
    b = os.path.basename(fn)
    if '_c8843' in b: return '43'
    if '_c8889' in b: return '89'
    if re.match(r'_c88_', b): return '37'
    m = re.search(r'_c89[bc]?(\d\d)_', b); return m.group(1) if m else None

D, S = {}, {}
for fn in glob.glob(os.path.join(B, '_c88*_all.res')):
    t = tag_of(fn)
    for line in open(fn, encoding='utf-8', errors='ignore'):
        q = line.strip().split('|')
        if len(q) >= 5:
            try: D[(t, int(q[0]))] = (int(q[1]), int(q[2]), int(q[3]))
            except: pass
for fn in glob.glob(os.path.join(B, '_c89b??_*.res')):
    t = tag_of(fn)
    for line in open(fn, encoding='utf-8', errors='ignore'):
        q = line.strip().split('|')
        if len(q) >= 3:
            try: S[(t, int(q[0]))] = int(q[2])
            except: pass

g = {'A_s0_even': [], 'B_s0_odd': [], 'C_s2': []}
for k, v in D.items():
    if k not in S or v[2] == 0: continue
    if abs(k[1]) > 2500: continue
    key = 'C_s2' if S[k] == 2 else ('A_s0_even' if v[2] % 2 == 0 else 'B_s0_odd')
    g[key].append((k[0], k[1], v[2]))
random.seed(23)
sel = []
for key, lst in g.items():
    random.shuffle(lst); sel += [(key,) + x for x in lst[:8]]
print('pool', {k: len(v) for k, v in g.items()}, 'sample', Counter(x[0] for x in sel))

lines = ["default(parisize,800000000);", "default(parisizemax,2500000000);",
         "E37=ellinit([0,0,1,-1,0]);", "E43=ellinit([0,1,1,0,0]);", "E89=ellinit([1,-2,0,0,1]);"]
for key, t, d, m in sel:
    lines.append('T=ellminimalmodel(ellinit(elltwist(E%s,%d))); C=ell2cover(T); R=ellrank(T,2); print("%s|%s|%d|",C,"|",R[1],"|",R[2]);' % (t, d, key, t, d))
lines.append("quit;")
fn = B + r'\_probe90b.gp'
open(fn, 'w', encoding='utf-8').write("\n".join(lines) + "\n")
r = subprocess.run([GP, '-q', '-f', fn], capture_output=True, text=True, cwd=B)
print('ERR', r.stderr[-600:])
print(r.stdout[-4000:])