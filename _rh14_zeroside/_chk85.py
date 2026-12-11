# -*- coding: utf-8 -*-
"""交叉核对：c^2 = (tam/2)*Sha 是否自洽"""
from collections import Counter, defaultdict
B = r'C:\proj2\_rh14_zeroside'

tam = {}
for ln in open(B + r'\_tam81.res', encoding='utf-8', errors='ignore'):
    f = ln.strip().split('|')
    if len(f) == 3 and f[0].startswith('-'):
        tam[int(f[0])] = int(f[1])

R = []
for ln in open(B + r'\_c81b.res', encoding='utf-8', errors='ignore'):
    f = ln.strip().split('|')
    if len(f) == 4 and f[0].startswith('-'):
        d = int(f[0])
        if d in tam:
            R.append((d, int(f[1]), int(f[2]), tam[d]))

print('旧样本 %d 行' % len(R))
print('\ntam  vs  c 奇偶（c>0）')
g = defaultdict(lambda: [0, 0, 0])
for d, c, h, t in R:
    if c == 0:
        continue
    g[t][0] += 1
    g[t][1] += (1 if c % 2 == 0 else 0)
    g[t][2] += (1 if c % 4 == 0 else 0)
for t in sorted(g):
    n, ev, f4 = g[t]
    print('  tam=%-2d  N=%-4d  c偶 %5.3f   c被4整除 %5.3f' % (t, n, ev / n, f4 / n))

print('\n逐行验 c^2/(tam/2) 是否为整平方')
bad = 0
for d, c, h, t in R:
    if c == 0 or t < 2:
        continue
    q = c * c * 2 // t
    if c * c * 2 % t or int(round(q ** 0.5)) ** 2 != q:
        bad += 1
        if bad <= 8:
            print('  不自洽: d=%d c=%d tam=%d  c^2/(tam/2)=%.2f' % (d, c, t, c * c / (t / 2)))
print('  tam≥8 且 c>0 的行中不自洽数: %d' % bad)

print('\n各 tam 的 c 取值样本')
for t in sorted(g):
    vals = [c for d, c, h, tt in R if tt == t and c > 0][:14]
    print('  tam=%-2d %s' % (t, vals))