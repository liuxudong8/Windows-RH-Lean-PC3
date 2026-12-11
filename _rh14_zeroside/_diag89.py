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

D, S, L = {}, {}, {}
for fn in glob.glob(os.path.join(B, '_c88*_all.res')):
    t = tag_of(fn)
    for line in open(fn, encoding='utf-8', errors='ignore'):
        q = line.strip().split('|')
        if len(q) >= 5:
            try: D[(t, int(q[0]))] = q
            except: pass
for fn in glob.glob(os.path.join(B, '_c89b??_*.res')):
    t = tag_of(fn)
    for line in open(fn, encoding='utf-8', errors='ignore'):
        q = line.strip().split('|')
        if len(q) >= 3:
            try: S[(t, int(q[0]))] = int(q[2])
            except: pass
for fn in glob.glob(os.path.join(B, '_c89??_*.res')):
    if re.search(r'_c89[bc]\d\d_', os.path.basename(fn)): continue
    t = tag_of(fn)
    for line in open(fn, encoding='utf-8', errors='ignore'):
        q = line.strip().split('|')
        if len(q) >= 5:
            try: L[(t, int(q[0]))] = q
            except: pass
print('D', len(D), 'S', len(S), 'L', len(L))

# 取 37 上 tam=0 的行
cand = [(k, D[k]) for k in D if k[0] == '37' and D[k][2] == '0']
print('37 tam=0 rows:', len(cand))
for k, q in cand[:6]:
    print('  ', k, q, '  s=', S.get(k), '  loc=', L.get(k))
print('S 覆盖 tam=0:', sum(1 for k, _ in cand if k in S))

# 交叉表：s × (m 奇偶) 仅对 37
cc = Counter()
for k, q in D.items():
    if k[0] != '37' or k not in S: continue
    m = abs(int(q[3]))
    cc[(S[k], m % 2, q[2] == '0')] += 1
print('\n37  (s, m奇=1, tam0) -> count')
for k in sorted(cc): print('  ', k, cc[k])