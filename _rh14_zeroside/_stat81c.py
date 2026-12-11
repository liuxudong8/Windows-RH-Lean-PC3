# -*- coding: utf-8 -*-
import math
from collections import Counter, defaultdict
rows = []
for ln in open(r'C:\proj2\_rh14_zeroside\_c81b.res', encoding='utf-8', errors='ignore'):
    ln = ln.strip()
    if not ln.startswith('-'):
        continue
    f = ln.split('|')
    if len(f) == 4:
        rows.append((int(f[0]), int(f[1]), int(f[2])))
nz = [r for r in rows if r[1] > 0]

def omega(n):
    n = abs(n); k = 0; p = 2
    while p * p <= n:
        if n % p == 0:
            k += 1
            while n % p == 0:
                n //= p
        p += 1 if p == 2 else 2
    if n > 1: k += 1
    return k

# 控制 |D|，看 c^2 与 omega(|D|)
for lo, hi in [(1024, 4096), (4096, 10000)]:
    print('|D| %d-%d' % (lo, hi))
    g = defaultdict(list)
    for d, c, h in nz:
        if lo <= -d < hi:
            g[omega(d)].append(c)
    for w in sorted(g):
        v = g[w]
        print('  omega=%d  N=%4d  mean c=%6.3f  mean c2=%7.2f' % (
            w, len(v), sum(v)/len(v), sum(x*x for x in v)/len(v)))

# 2-进结构
print('\n按 D mod 8 分组（|D| 在 [1024,10000)）')
g = defaultdict(list)
for d, c, h in nz:
    if 1024 <= -d < 10000:
        g[(-d) % 8].append(c)
for k in sorted(g):
    v = g[k]
    print('  |D|%%8=%d  N=%4d  mean c2=%7.2f' % (k, len(v), sum(x*x for x in v)/len(v)))

# 直接看一段具体的
print('\n|D| 在 [8000,8300) 的行（D, c, h, omega）')
seg = sorted([(d, c, h, omega(d)) for d, c, h in nz if 8000 <= -d < 8300], key=lambda t: -t[2])
for t in seg:
    print('  %6d  c=%2d  h=%3d  w=%d' % t)