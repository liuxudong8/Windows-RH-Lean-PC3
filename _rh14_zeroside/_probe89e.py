# -*- coding: utf-8 -*-
"""89 号：判 1404 行矛盾在哪一侧 —— 直接算扭曲线极小模型的实周期"""
import os, glob, re, random, subprocess, math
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
    m = re.search(r'_c89[bc]?(\d\d)_', b)
    return m.group(1) if m else None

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

groups = {'A_s0_even': [], 'B_s0_odd': [], 'C_s2_even': []}
for k, v in D.items():
    if k not in S or v[2] == 0: continue
    key = 'C_s2_even' if S[k] == 2 else ('A_s0_even' if v[2] % 2 == 0 else 'B_s0_odd')
    groups[key].append((k[0], k[1], v[2], v[1]))   # curve, d, m, tam

random.seed(7)
sel = []
for g, lst in groups.items():
    random.shuffle(lst)
    sel += [(g,) + x for x in lst[:10]]
print('sample', Counter(x[0] for x in sel))

Om = {'37': 5.9869172924639192596640199589050163556,
      '43': 5.4686895299675838243793677193895219940,
      '89': 5.5526265645768008704998067495123865662}

lines = ["default(parisize,400000000);", "default(parisizemax,1500000000);",
         "E37=ellinit([0,0,1,-1,0]);", "E43=ellinit([0,1,1,0,0]);", "E89=ellinit([1,-2,0,0,1]);"]
for g, t, d, m, tam in sel:
    lines.append('T=ellminimalmodel(ellinit(elltwist(E%s,%d))); print("%s|%s|%d|",T.omega[1]);' % (t, d, g, t, d))
lines.append("quit;")
fn = B + r'\_probe89e.gp'
open(fn, 'w', encoding='utf-8').write("\n".join(lines) + "\n")
r = subprocess.run([GP, '-q', '-f', fn], capture_output=True, text=True, cwd=B)
print(r.stdout[-3000:], r.stderr[-500:])

rows = []
for line in r.stdout.splitlines():
    if '|' not in line or line.startswith(' '): continue
    q = line.strip().split('|')
    if len(q) < 4: continue
    try:
        g, t, d, om = q[0], q[1], int(q[2]), float(q[3])
    except: continue
    rows.append((g, t, d, om))

print('\n%-11s %3s %8s %6s %8s' % ('group', 'cv', 'd', 'm', 'om*V/Om'))
ratios = {}
for g, t, d, om in rows:
    v = s = None
    for (gg, tt, dd, mm, tam) in sel:
        if tt == t and dd == d:
            s, mm_, tam = gg, mm, tam
            break
    m = [x[3] for x in sel if x[1] == t and x[2] == d]
    m = m[0] if m else 0
    r_ = om * math.sqrt(abs(d)) / Om[t]
    print('%-11s %3s %8d %6d %8.4f' % (g, t, d, m, r_))
    ratios.setdefault(g, []).append(round(r_, 3))
print()
for g in ratios: print(g, Counter(ratios[g]))