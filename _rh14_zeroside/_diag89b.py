# -*- coding: utf-8 -*-
import os, glob, re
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
            try: D[(t, int(q[0]))] = (int(q[1]), int(q[2]), int(q[3]))
            except: pass
for fn in glob.glob(os.path.join(B, '_c89b??_*.res')):
    t = tag_of(fn)
    for line in open(fn, encoding='utf-8', errors='ignore'):
        q = line.strip().split('|')
        if len(q) >= 3:
            try: S[(t, int(q[0]))] = int(q[2])
            except: pass

def v2n(x):
    x = abs(int(x)); k = 0
    while x and x % 2 == 0: x //= 2; k += 1
    return k

# 只用 m>0 的行
ok = [k for k in D if k in S and D[k][2] > 0]
bad = [k for k in D if D[k][2] == 0]
print('valid', len(ok), ' placeholder(m=0)', len(bad))

print('\ns × Sha奇偶（仅 m>0）')
c = Counter()
for k in ok:
    c[(S[k], D[k][2] % 2 == 0)] += 1
for s in (0, 2):
    e, o = c[(s, True)], c[(s, False)]
    print('  s=%d n=%d Sha偶=%d (%.4f)' % (s, e + o, e, e / max(e + o, 1)))

print('\n[s, v2(Δ), Sha偶]')
c2 = Counter()
for k in ok:
    c2[(S[k], min(v2n(k[1]), 3), D[k][2] % 2 == 0)] += 1
for key in sorted(c2):
    print('  ', key, c2[key])

print('\nSha 偶 的行按 v2(Δ) 分布（s=0 与 s=2 分开）')
for s in (0, 2):
    tot = Counter(); ev = Counter()
    for k in ok:
        if S[k] != s: continue
        v = min(v2n(k[1]), 3)
        tot[v] += 1
        if D[k][2] % 2 == 0: ev[v] += 1
    print('  s=%d' % s, {v: '%d/%d' % (ev[v], tot[v]) for v in sorted(tot)})
print('\nplaceholder 行的 v2(Δ) 分布:', dict(sorted(Counter(min(v2n(k[1]),3) for k in bad).items())))