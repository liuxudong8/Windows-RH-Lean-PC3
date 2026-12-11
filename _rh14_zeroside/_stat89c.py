# -*- coding: utf-8 -*-
import os, glob
from collections import Counter, defaultdict
B = r'C:\proj2\_rh14_zeroside'

# --- 1. decode: d -> c (v2 of Sha)
dec = {}
for fn in ['_c88_all.res', '_c8843_all.res', '_c8889_all.res']:
    p = os.path.join(B, fn)
    if not os.path.exists(p): continue
    for line in open(p, encoding='utf-8', errors='ignore'):
        q = line.strip().split('|')
        if len(q) < 4: continue
        try:
            dec[int(q[0])] = int(q[1])
        except: pass
print('decode rows', len(dec))

# --- 2. s from _c89b*
smap = {}
for fn in glob.glob(os.path.join(B, '_c89b??_*.res')):
    for line in open(fn, encoding='utf-8', errors='ignore'):
        q = line.strip().split('|')
        if len(q) < 3: continue
        try: smap[int(q[0])] = int(q[2])
        except: pass
print('s rows', len(smap))

# --- 3. tors / w from _c89c*
tmap, wmap = {}, {}
for fn in glob.glob(os.path.join(B, '_c89c??_*.res')):
    for line in open(fn, encoding='utf-8', errors='ignore'):
        q = line.strip().split('|')
        if len(q) < 3: continue
        try:
            d = int(q[0]); tmap[d] = int(q[1]); wmap[d] = int(q[2])
        except: pass
print('tors rows', len(tmap), Counter(tmap.values()), 'w', Counter(wmap.values()))

# --- 4. joint table
joint = Counter()
for d, s in smap.items():
    if d in dec:
        joint[(s, (dec[d]**2).bit_length() - 1 if False else 0)] = 0
jt = Counter()
for d, s in smap.items():
    if d not in dec: continue
    c = abs(dec[d]); v2 = 0
    while c % 2 == 0 and c > 0:
        c //= 2; v2 += 1
    jt[(s, 2*v2)] += 1
print('\n[s, v2(#Sha)] joint:')
for s in sorted({k[0] for k in jt}):
    row = {k[1]: v for k, v in jt.items() if k[0] == s}
    tot = sum(row.values())
    print('  s=%d  tot=%d  %s' % (s, tot, dict(sorted(row.items()))))

# --- 5. which v2=2 rows have s=2
bad = [(d, dec[d]) for d, s in smap.items() if s == 2 and d in dec and abs(dec[d]) % 4 == 2]
print('\nv2=2 & s=2  count =', len(bad), bad[:12])