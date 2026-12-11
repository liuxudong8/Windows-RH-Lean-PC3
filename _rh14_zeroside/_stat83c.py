# -*- coding: utf-8 -*-
"""83c：把 2-秩(t)、4-秩(has4)、总2-部(h2) 三者分开"""
import math
from collections import defaultdict

c = {}
for ln in open(r'C:\proj2\_rh14_zeroside\_c81b.res', encoding='utf-8', errors='ignore'):
    f = ln.strip().split('|')
    if len(f) == 4 and f[0].startswith('-'):
        c[int(f[0])] = (int(f[1]), int(f[2]))
tam = {}
for ln in open(r'C:\proj2\_rh14_zeroside\_tam81.res', encoding='utf-8', errors='ignore'):
    f = ln.strip().split('|')
    if len(f) == 3 and f[0].startswith('-'):
        tam[int(f[0])] = int(f[1])


def dop(n):
    n = abs(n)
    while n % 2 == 0:
        n //= 2
    k = 0; p = 3
    while p * p <= n:
        if n % p == 0:
            k += 1
            while n % p == 0:
                n //= p
        p += 2
    if n > 1:
        k += 1
    return k


def v2(n):
    return (n & -n).bit_length() - 1


R = []
for d, (cc, h) in c.items():
    if cc == 0:
        continue
    N = -d
    t = (1 if N % 2 == 0 else 0) + dop(N)
    sh = 2 * cc * cc // tam[d]
    R.append(dict(N=N, c=cc, h=h, sha=sh, tam=tam[d], t=t, h2=v2(h), s2=v2(sh),
                  has4=1 if v2(h) > t - 1 else 0, hodd=h >> v2(h)))
R = [r for r in R if r['N'] >= 512]

print('N =', len(R))
print()
print('=== 1. t (2-秩+1) x P(Sha 偶) ===')
tab = defaultdict(lambda: [0, 0])
for r in R:
    tab[r['t']][0 if r['s2'] == 0 else 1] += 1
for k in sorted(tab):
    a, b = tab[k]
    print('  t=%d  N=%-4d P(Sha偶)=%.3f  mean Sha=%6.2f' % (k, a + b, b / (a + b), 0))
tab2 = defaultdict(lambda: [0.0, 0])
for r in R:
    tab2[r['t']][0] += r['sha']; tab2[r['t']][1] += 1
for k in sorted(tab2):
    print('  t=%d mean Sha=%.2f' % (k, tab2[k][0] / tab2[k][1]))

print()
print('=== 2. t x has4 → P(Sha 偶), mean Sha ===')
print('  t  has4   N     P(Sha偶)   meanSha   mean|D|   meanh2')
for t_ in sorted(set(r['t'] for r in R)):
    for h4 in (0, 1):
        s = [r for r in R if r['t'] == t_ and r['has4'] == h4]
        if len(s) < 25:
            continue
        print('  %d   %d    %-4d   %.3f     %6.2f    %6.0f   %.2f'
              % (t_, h4, len(s), sum(1 for r in s if r['s2'] > 0) / len(s),
                 sum(r['sha'] for r in s) / len(s), sum(r['N'] for r in s) / len(s),
                 sum(r['h2'] for r in s) / len(s)))

print()
print('=== 3. 只看 h 为奇数的行（2-Sylow 平凡）vs h 偶 ===')
for lab, cond in (('h odd', lambda r: r['h2'] == 0), ('h even', lambda r: r['h2'] > 0)):
    s = [r for r in R if cond(r)]
    print('  %-7s N=%-4d P(Sha偶)=%.3f  mean Sha=%6.2f  mean|D|=%.0f  mean t=%.2f'
          % (lab, len(s), sum(1 for r in s if r['s2'] > 0) / len(s),
             sum(r['sha'] for r in s) / len(s), sum(r['N'] for r in s) / len(s),
             sum(r['t'] for r in s) / len(s)))

print()
print('=== 4. 固定 |D| 窗口 + 固定 t，看 h2 的作用（唯一干净的三控）===')
for lo, hi in [(512, 2048), (2048, 4096), (4096, 10001)]:
    for t_ in (1, 2, 3):
        s = [r for r in R if lo <= r['N'] < hi and r['t'] == t_]
        if len(s) < 50:
            continue
        a = [r for r in s if r['h2'] <= t_ - 1]
        b = [r for r in s if r['h2'] >= t_]
        if not a or not b:
            continue
        print('  |D|[%d,%d) t=%d  h2<=t-1: N=%-3d P(偶)=%.3f meanSha=%5.2f | h2>=t: N=%-3d P(偶)=%.3f meanSha=%5.2f'
              % (lo, hi, t_, len(a), sum(1 for r in a if r['s2'] > 0) / len(a),
                 sum(r['sha'] for r in a) / len(a),
                 len(b), sum(1 for r in b if r['s2'] > 0) / len(b),
                 sum(r['sha'] for r in b) / len(b)))

print()
print('=== 5. 控制 tam 后的 P(Sha 偶) ===')
for tt in sorted(set(r['tam'] for r in R)):
    s = [r for r in R if r['tam'] == tt]
    print('  tam=%-2d N=%-4d P(Sha偶)=%.3f  mean Sha=%.2f  mean t=%.2f  mean h2=%.2f'
          % (tt, len(s), sum(1 for r in s if r['s2'] > 0) / len(s),
             sum(r['sha'] for r in s) / len(s), sum(r['t'] for r in s) / len(s),
             sum(r['h2'] for r in s) / len(s)))

print()
print('=== 6. 奇部的斜率（分 t 固定，OLS 残差法）===')
def ols(xs, ys):
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
    sxx = sum((v - mx) ** 2 for v in xs)
    if sxx == 0:
        return None
    return sum((xs[i] - mx) * (ys[i] - my) for i in range(n)) / sxx


for t_ in (1, 2, 3):
    s = [r for r in R if r['t'] == t_]
    b1 = ols([math.log(r['N']) for r in s], [math.log(r['sha']) for r in s])
    res = [(math.log(r['N']), math.log(r['sha']) - b1 * math.log(r['N'])) for r in s]
    b2 = ols([v[0] for v in res], [v[1] for v in res])
    b3 = ols([math.log(r['hodd']) for r in s], [v[1] for v in res])
    print('  t=%d N=%-4d logN 斜率 %+.3f | 残差对 log h_odd 斜率 %+.3f' % (t_, len(s), b1, b3))