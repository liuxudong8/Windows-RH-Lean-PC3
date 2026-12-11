# -*- coding: utf-8 -*-
import os, glob, re
from collections import Counter
B = r'C:\proj2\_rh14_zeroside'

def tag_of(fn):
    b = os.path.basename(fn)
    if '_c8843' in b: return '43'
    if '_c8889' in b: return '89'
    if '_c88_' in b or '_c88.' in b: return '37'
    for t in ('37', '43', '89'):
        if re.search(r'_c89[bc]%s_' % t, b): return t
    return None

def load(patterns, idx):
    out = {}
    for pat in patterns:
        for fn in glob.glob(os.path.join(B, pat)):
            t = tag_of(fn)
            if t is None: continue
            for line in open(fn, encoding='utf-8', errors='ignore'):
                q = line.strip().split('|')
                if len(q) <= idx: continue
                try: out[(t, int(q[0]))] = int(q[idx])
                except: pass
    return out

dec = load(['_c88_all.res', '_c8843_all.res', '_c8889_all.res'], 1)
sm  = load(['_c89b??_*.res'], 2)
tor = load(['_c89c??_*.res'], 1)
w   = load(['_c89c??_*.res'], 2)
print('dec', len(dec), 's', len(sm), 'tors', len(tor), Counter(tor.values()), 'w', Counter(w.values()))

jt = Counter(); per = {}
for k, s in sm.items():
    if k not in dec: continue
    c = abs(dec[k]); v2 = 0
    while c and c % 2 == 0:
        c //= 2; v2 += 1
    jt[(s, 2*v2)] += 1
    per.setdefault(k[0], Counter())[(s, 2*v2)] += 1
print('\nmerged [s, v2(#Sha)]:')
for s in sorted({k[0] for k in jt}):
    row = {k[1]: v for k, v in jt.items() if k[0] == s}
    print('  s=%d tot=%d %s' % (s, sum(row.values()), dict(sorted(row.items()))))
print('\nper curve:')
for t in ('37', '43', '89'):
    for s in (0, 2):
        row = {k[1]: v for k, v in per[t].items() if k[0] == s}
        if row: print('  %s s=%d tot=%d %s' % (t, s, sum(row.values()), dict(sorted(row.items()))))

# s 与 "Sha 偶" 的关系
c2 = Counter()
for k, s in sm.items():
    if k not in dec: continue
    c2[(s, 1 if abs(dec[k]) != 1 else 0)] += 1
print('\n[s, Sha even?]:', dict(c2))
tot_s2 = sum(v for (s, e), v in c2.items() if s == 2)
print('s=2: even=%d/%d  s=0: even=%d/%d' % (
    c2[(2, 1)], tot_s2, c2[(0, 1)], sum(v for (s, e), v in c2.items() if s == 0)))