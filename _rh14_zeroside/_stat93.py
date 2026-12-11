# -*- coding: utf-8 -*-
import os, math, glob, statistics
from collections import Counter
B = r'C:\proj2\_rh14_zeroside'
rows = []
for fn in sorted(glob.glob(os.path.join(B,'_c93_s*.res'))):
    for l in open(fn, encoding='utf-8', errors='ignore'):
        q = l.strip().split('|')
        if len(q) == 6 and q[0].startswith('-'):
            rows.append((int(q[0]), int(q[1]), int(q[2]), int(q[3]), int(q[4]), q[5]))
print('rows', len(rows), 'unique d', len(set(r[0] for r in rows)))
r0 = [r for r in rows if r[1]==1]
r2 = [r for r in rows if r[1]==2]
print('rank0', len(r0), ' rank>=2', len(r2))
print('|d| range', min(abs(r[0]) for r in rows), max(abs(r[0]) for r in rows))

def wilson(k,n,z=1.96):
    p=k/n; den=1+z*z/n; c=(p+z*z/(2*n))/den
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return (max(0,c-h), min(1,c+h))

# rank0: Sha even  <=> nCv>=2 ; also check L-side cs
e0 = [r for r in r0 if r[2] >= 2]
nE0 = [r for r in r0 if r[4] > 0 and r[3] > 0]
agree = sum(1 for r in r0 if (r[2]>=2) == (r[3] % 2 == 0))
print()
print('=== 67a1 rank0 层 ===')
print('Sha 偶 (nCv>=2): %d/%d = %.2f%%  95%%CI [%.2f, %.2f]' % (
    len(e0), len(r0), 100*len(e0)/len(r0), *[100*x for x in wilson(len(e0), len(r0))]))
bad_cs = [r for r in r0 if r[3] == 0]
print('cs==0 (非整平方/解码失败):', len(bad_cs))
print('nCv>=2 <-> cs 偶 一致: %d/%d' % (agree, len(r0)))
print('nCv dist rank0:', dict(Counter(r[2] for r in r0)))
print('cs dist rank0 (top):', dict(sorted(Counter(r[3] for r in r0).items())[:8]))

# rank>=2: Sha[2] != 0 <=> nCv > 2
print()
print('=== 67a1 rank>=2 层 ===')
e2 = [r for r in r2 if r[2] > 2]
n2 = len(r2)
k2 = len(e2)
print('Sha[2]!=0 (nCv>2): %d/%d = %.2f%%' % (k2, n2, 100*k2/n2))
print('  95%%CI 上界 %.2f%% (Wilson) / %.2f%% (3/n 规则)' % (100*wilson(k2,n2)[1], 100*min(100,300.0/n2)))
print('nCv dist rank2:', dict(Counter(r[2] for r in r2)))

# per region
print()
print('=== 分区（|d| 三段）===')
segs = {'R1 33k-40k': lambda a: 33000 <= a <= 40000,
        'R2 17k-24k': lambda a: 17000 <= a <= 24000,
        'R3 3k-10k':  lambda a: 3000 <= a <= 10000}
for name, f in segs.items():
    S = [r for r in rows if f(abs(r[0]))]
    s0 = [r for r in S if r[1]==1]; s2 = [r for r in S if r[1]==2]
    d0 = 100*sum(1 for r in s0 if r[2]>=2)/max(1,len(s0))
    d2 = 100*sum(1 for r in s2 if r[2]>2)/max(1,len(s2))
    print('%-12s rows=%4d  rank0=%4d (Sha偶 %5.2f%%)  rank2=%3d (Sha[2] %5.2f%%, %d 例)' % (
        name, len(S), len(s0), d0, len(s2), d2, sum(1 for r in s2 if r[2]>2)))

# 37a1 matched bins for reference
print()
print('=== 37a1 同区间参照（上一轮十分位表）===')
print('bin9 33828-39988: Sha偶 24.87%  rank2密度 8.77%')
print('bin6 16199-22123: Sha偶 26.51%  rank2密度 ~10%')
print('bin0 3-1972    : Sha偶 19.95%  rank2密度 13.92%')
