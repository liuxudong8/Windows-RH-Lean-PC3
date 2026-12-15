# -*- coding: utf-8 -*-
"""90 号探针 c：大 |Δ| 上的 nCv 与解码奇偶对齐 + 计时"""
import os, glob, re, random, subprocess, time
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

# 三层 |Δ| 分档 × 奇偶
buckets = {('s0even', 0), ('s0even', 1), ('s0even', 2), ('s0odd', 0), ('s0odd', 1), ('s0odd', 2)}
pool = {}
for k, v in D.items():
    if k not in S or v[2] == 0: continue
    A = abs(k[1])
    tier = 0 if A < 3000 else (1 if A < 15000 else 2)
    tag = ('s2' if S[k] == 2 else ('s0even' if v[2] % 2 == 0 else 's0odd'), tier)
    pool.setdefault(tag, []).append((k[0], k[1], v[2]))
random.seed(31)
keys = sorted(pool, key=lambda x: (x[0], x[1]))
sel = []
for tag in keys:
    if tag[0] == 's2' and tag[1] != 2: continue
    random.shuffle(pool[tag]); sel += [(tag,) + x for x in pool[tag][:4]]
print('tags', {t: len(v) for t, v in sorted(pool.items(), key=lambda z: str(z[0]))})
print('sel', len(sel))

lines = ["default(parisize,1500000000);", "default(parisizemax,4000000000);",
         "E37=ellinit([0,0,1,-1,0]);", "E43=ellinit([0,1,1,0,0]);", "E89=ellinit([1,-2,0,0,1]);"]
for tag, t, d, m in sel:
    lines.append('T=ellminimalmodel(ellinit(elltwist(E%s,%d))); tt=getabstime(); nC=#ell2cover(T); print("%s|%s|%d|",nC,"|",getabstime()-tt);' % (t, d, str(tag), t, d))
lines.append("quit;")
fn = B + r'\_probe90d.gp'
open(fn, 'w', encoding='utf-8').write("\n".join(lines) + "\n")
t0 = time.time()
r = subprocess.run([GP, '-q', '-f', fn], capture_output=True, text=True, cwd=B)
el = time.time() - t0
print('wall %.1f s' % el, 'ERR', r.stderr[-200:])
rows = []
for line in r.stdout.splitlines():
    if '|' not in line: continue
    q = line.strip().split('|')
    if len(q) < 5: continue
    rows.append(q)
print('\n%-32s %3s %7s %5s %4s %6s' % ('tag', 'cv', 'd', 'm', 'nCv', 'ms'))
mm = 0
for q in rows:
    cand = [x[3] for x in sel if x[1] == q[1] and str(x[2]) == q[2]]
    m = cand[0] if cand else 0
    pred = 0 if m % 2 == 1 else 2
    ok = ''
    if int(q[3]) != pred:
        ok = '  <<< 不一致'; mm += 1
    print('%-32s %3s %7s %5d %4s %6s%s' % (q[0], q[1], q[2], m, q[3], q[4], ok))
print('\nmismatch vs decode:', mm, '/', len(rows))
print('nCv dist:', dict(Counter(q[3] for q in rows)))