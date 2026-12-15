# -*- coding: utf-8 -*-
"""89 号：审计 1404 行的 tam —— 独立重算 prod c_p 与存档值对比"""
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
    groups[key].append((k[0], k[1], v[1], v[2]))
random.seed(11)
sel = []
for g, lst in groups.items():
    random.shuffle(lst); sel += [(g,) + x for x in lst[:8]]
print('sample', Counter(x[0] for x in sel))

lines = ["default(parisize,400000000);", "default(parisizemax,1500000000);",
         "E37=ellinit([0,0,1,-1,0]);", "E43=ellinit([0,1,1,0,0]);", "E89=ellinit([1,-2,0,0,1]);"]
for g, t, d, tam_old, m in sel:
    NC = {'37': 37, '43': 43, '89': 89}[t]
    body = ('T=ellminimalmodel(ellinit(elltwist(E%s,%d)));'
            'DD=abs(%d); pp=divisors(DD); tam=1; bad=0;'
            'for(i=1,#pp, p=pp[i]; if(isprime(p), lr=elllocalred(T,p); tam=tam*lr[4]));'
            'lr0=elllocalred(T,%d); tam=tam*lr0[4];'
            'print("%s|%s|%d|",tam);') % (t, d, d, NC, g, t, d)
    lines.append(body)
lines.append("quit;")
fn = B + r'\_probe89f.gp'
open(fn, 'w', encoding='utf-8').write("\n".join(lines) + "\n")
r = subprocess.run([GP, '-q', '-f', fn], capture_output=True, text=True, cwd=B)
out = [l for l in r.stdout.splitlines() if '|' in l]
print('got', len(out), 'err', r.stderr[-300:])

print('\n%-11s %3s %8s %7s %7s' % ('group', 'cv', 'd', 'tam_old', 'tam_new'))
bad = []
for line in out:
    q = line.strip().split('|')
    if len(q) < 4: continue
    g, t, d, tn = q[0], q[1], int(q[2]), int(q[3])
    old = [x[3] for x in sel if x[1] == t and x[2] == d][0]
    print('%-11s %3s %8d %7d %7d %s' % (g, t, d, old, tn, '' if old == tn else '   <<<'))
    if old != tn: bad.append((g, t, d, old, tn))
print('\nmismatch', len(bad), Counter((b[0], b[4] / max(b[3], 1)) for b in bad))