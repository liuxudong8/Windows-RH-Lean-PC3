# -*- coding: utf-8 -*-
import math
from collections import Counter, defaultdict

c_rows = {}
for ln in open(r'C:\proj2\_rh14_zeroside\_c81b.res', encoding='utf-8', errors='ignore'):
    ln = ln.strip()
    if ln.startswith('-'):
        f = ln.split('|')
        if len(f) == 4:
            c_rows[int(f[0])] = (int(f[1]), int(f[2]))

tam = {}
for ln in open(r'C:\proj2\_rh14_zeroside\_tam81.res', encoding='utf-8', errors='ignore'):
    ln = ln.strip()
    if ln.startswith('-'):
        f = ln.split('|')
        if len(f) == 3:
            tam[int(f[0])] = (int(f[1]), int(f[2]))

data = []
for d, (c, h) in c_rows.items():
    if c == 0:
        continue
    t = tam[d][0]
    sha2 = 2 * c * c // t
    data.append((d, c, h, t, sha2))

bad = [r for r in data if 2 * r[1] * r[1] % r[3] != 0 or int(math.isqrt(2*r[1]*r[1]//r[3]))**2 != 2*r[1]*r[1]//r[3]]
print('非零行 %d，其中 Sha 不是整平方的：%d' % (len(data), len(bad)))
for r in bad[:8]:
    print('   ', r)
print('Tamagawa 积取值:', Counter(r[3] for r in data))
print('与 L=0 行的 tam:', Counter(tam[d][0] for d, (c, h) in c_rows.items() if c == 0))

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

def spear(xs, ys):
    n = len(xs)
    def rank(v):
        s = sorted(range(n), key=lambda i: v[i]); r = [0]*n
        for k, i in enumerate(s): r[i] = k
        return r
    rx, ry = rank(xs), rank(ys)
    mx = sum(rx)/n; my = sum(ry)/n
    num = sum((rx[i]-mx)*(ry[i]-my) for i in range(n))
    den = math.sqrt(sum((v-mx)**2 for v in rx) * sum((v-my)**2 for v in ry))
    return num/den if den else 0

print('\n=== 分解：c² = (tam/2)·Sha ===')
for lo, hi in [(1024, 4096), (4096, 10000)]:
    seg = [r for r in data if lo <= -r[0] < hi]
    print('\n|Δ| %d-%d  N=%d' % (lo, hi, len(seg)))
    for t in sorted(set(r[3] for r in seg)):
        s = [r for r in seg if r[3] == t]
        if len(s) < 5: continue
        print('  tam=%d  N=%3d  mean c2=%7.2f  mean Sha=%7.2f' % (
            t, len(s), sum(r[1]**2 for r in s)/len(s), sum(r[4] for r in s)/len(s)))
    print('  Spearman(h, c²)   = %+.3f' % spear([r[2] for r in seg], [r[1]**2 for r in seg]))
    print('  Spearman(h, Sha)  = %+.3f' % spear([r[2] for r in seg], [r[4] for r in seg]))
    print('  Spearman(h, tam)  = %+.3f' % spear([r[2] for r in seg], [r[3] for r in seg]))

print('\n=== ω 的效应是否也被 Tamagawa 吸走 ===')
for lo, hi in [(4096, 10000)]:
    seg = [r for r in data if lo <= -r[0] < hi]
    print('|Δ| %d-%d' % (lo, hi))
    print('  %-4s %-4s %5s %8s %8s %8s' % ('ω', 'tam', 'N', 'mean c2', 'mean Sha', 'frac tam8'))
    for w in range(1, 6):
        sw = [r for r in seg if omega(r[0]) == w]
        if len(sw) < 5: continue
        for t in sorted(set(r[3] for r in sw)):
            s = [r for r in sw if r[3] == t]
            if len(s) < 5: continue
            print('  %-4d %-4d %5d %8.2f %8.2f' % (w, t, len(s), sum(r[1]**2 for r in s)/len(s), sum(r[4] for r in s)/len(s)))
        print('  %-4d %-4s %5d %8.2f %8.2f %8.2f' % (w, '全', len(sw),
              sum(r[1]**2 for r in sw)/len(sw), sum(r[4] for r in sw)/len(sw),
              sum(1 for r in sw if r[3] == 8)/len(sw)))

print('\n=== 全部非零行的总体分解 ===')
print('Spearman(h, c²)  = %+.3f' % spear([r[2] for r in data], [r[1]**2 for r in data]))
print('Spearman(h, Sha) = %+.3f' % spear([r[2] for r in data], [r[4] for r in data]))
print('mean c² = %.2f, mean Sha = %.2f' % (sum(r[1]**2 for r in data)/len(data), sum(r[4] for r in data)/len(data)))