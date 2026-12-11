# -*- coding: utf-8 -*-
import os, glob, re
from collections import Counter
B = r'C:\proj2\_rh14_zeroside'
def tag_of(fn):
    b = os.path.basename(fn)
    if '_c8843' in b: return '43'
    if '_c8889' in b: return '89'
    if re.match(r'_c88_', b): return '37'
    m = re.search(r'_c89[bc]?(\d\d)_', b); return m.group(1) if m else None
raw = Counter(); ph = Counter(); phtam0 = Counter(); tot = Counter()
for fn in glob.glob(os.path.join(B, '_c88*_all.res')):
    t = tag_of(fn)
    for line in open(fn, encoding='utf-8', errors='ignore'):
        q = line.strip().split('|')
        if len(q) < 5: continue
        try: m = int(q[3]); tam = int(q[2])
        except: continue
        tot[t] += 1
        if m == 0:
            ph[t] += 1
            if tam == 0: phtam0[t] += 1
print('rows', dict(tot), sum(tot.values()))
print('placeholder', dict(ph), sum(ph.values()))
print('placeholder & tam=0', dict(phtam0), sum(phtam0.values()))