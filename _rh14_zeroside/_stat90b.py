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

D, N = {}, {}
for fn in glob.glob(os.path.join(B, '_c88*_all.res')):
    t = tag_of(fn)
    for line in open(fn, encoding='utf-8', errors='ignore'):
        q = line.strip().split('|')
        if len(q) >= 5:
            try: D[(t, int(q[0]))] = (int(q[1]), int(q[2]), int(q[3]))
            except: pass
for line in open(B + r'\_c90_all.res', encoding='utf-8'):
    q = line.strip().split('|')
    try: N[(q[0], int(q[1]))] = int(q[2])
    except: pass

for ncv in (0, 2, 4):
    ms = Counter(D[k][2] for k in D if D[k][2] > 0 and N.get(k) == ncv)
    print('nCv=%d  (有效行 %d)  m=√#Sha 分布: %s' % (ncv, sum(ms.values()), dict(sorted(ms.items()))))
print()
print('nCv=4 的行:', [(k, D[k]) for k in N if N[k] == 4])
print()
ph = [(k, N[k]) for k in D if D[k][2] == 0]
print('解码失败行 nCv 分布:', dict(Counter(n for _, n in ph)), len(ph))
# 偏差量化
odd_valid = sum(1 for k in D if D[k][2] > 0 and abs(D[k][2]) % 2 == 1)
print('\n有效行 P(Sha 奇) = %d/%d = %.4f' % (odd_valid, 7962, odd_valid / 7962))
print('若 933 行全为偶：%d/%d = %.4f' % (odd_valid, 8895, odd_valid / 8895))