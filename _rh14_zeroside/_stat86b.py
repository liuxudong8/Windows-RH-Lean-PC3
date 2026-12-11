# -*- coding: utf-8 -*-
"""86 号补：控住 tam 之后 t 是否还在"""
import math
from collections import defaultdict
B = r'C:\proj2\_rh14_zeroside'

rows = {}
for i in (1, 2, 3, 4):
    for ln in open(B + r'\_c86_%d.res' % i, encoding='utf-8', errors='ignore'):
        s = ln.strip()
        if s and not s.startswith('#'):
            f = s.split('|')
            rows[int(f[0])] = (int(f[1]), int(f[2]), f[3])
tam = {}
for ln in open(B + r'\_tam86.res', encoding='utf-8', errors='ignore'):
    f = ln.strip().split('|')
    if len(f) == 2 and f[0].startswith('-') and f[1].isdigit():
        tam[int(f[0])] = int(f[1])


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def dop(n):
    k = 0
    while n % 2 == 0:
        n //= 2
    p = 3
    while p * p <= n:
        if n % p == 0:
            k += 1
            while n % p == 0:
                n //= p
        p += 2
    if n > 1:
        k += 1
    return k


def chi2_sf(x, df):
    if df == 1:
        return math.erfc(math.sqrt(x / 2))
    if df == 2:
        return math.exp(-x / 2)
    a = df / 2.0; xx = x / 2.0
    if xx < a + 1:
        term = 1.0 / a; tot = term; n = 1
        while n < 500:
            term *= xx / (a + n); tot += term
            if abs(term) < 1e-16 * abs(tot):
                break
            n += 1
        return max(0.0, 1.0 - math.exp(-xx + a * math.log(xx) - math.lgamma(a)) * tot)
    tiny = 1e-300
    b = xx + 1 - a; cc = 1 / tiny; dd = 1 / b; h = dd
    for i in range(1, 300):
        an = -i * (i - a); b += 2
        dd = an * dd + b; dd = tiny if abs(dd) < tiny else dd
        cc = b + an / cc; cc = tiny if abs(cc) < tiny else cc
        dd = 1 / dd; de = dd * cc; h *= de
        if abs(de - 1) < 1e-16:
            break
    return math.exp(-xx + a * math.log(xx) - math.lgamma(a)) * h


S = []
for d, (c, h, res) in rows.items():
    if c == 0 or d not in tam:
        continue
    k = v2(tam[d])
    S.append(dict(d=d, N=-d, c=c, h=h, tam=tam[d], t=dop(-d) + (1 if (-d) % 2 == 0 else 0),
                  k=k, odd=1 if v2(c) == k // 2 else 0))

print('=== 交叉表 t × tam：N 与 P(Sha 奇) ===')
g = defaultdict(lambda: [0, 0])
for r in S:
    g[(r['t'], r['tam'])][0] += 1
    g[(r['t'], r['tam'])][1] += r['odd']
for t in (1, 2, 3, 4):
    line = 't=%d  ' % t
    for tm in (1, 2, 4, 8, 16, 32):
        if (t, tm) in g:
            n, e = g[(t, tm)]
            line += 'tam%-2d %4d/%.2f  ' % (tm, n, e / n)
    print(' ', line)

print('\n=== 控住 tam=2 之后 ===')
for cond, lab in ((lambda r: r['tam'] == 2, 'tam=2 全体'),
                  (lambda r: r['tam'] >= 8, 'tam>=8'),
                  (lambda r: r['tam'] in (1, 4, 16), 'tam∈{1,4,16}')):
    sub = [r for r in S if cond(r)]
    A = [r for r in sub if r['t'] == 1]; Bb = [r for r in sub if r['t'] >= 2]
    if len(A) < 15 or len(Bb) < 15:
        print('  %-14s t=1 %d, t>=2 %d  样本不足' % (lab, len(A), len(Bb)))
        continue
    pa = sum(r['odd'] for r in A) / len(A); pb = sum(r['odd'] for r in Bb) / len(Bb)
    se = math.sqrt(pa * (1 - pa) / len(A) + pb * (1 - pb) / len(Bb))
    print('  %-14s t=1 %.3f(%d)  t>=2 %.3f(%d)  差 %+.3f  z=%.2f  p=%.3g'
          % (lab, pa, len(A), pb, len(Bb), pa - pb, (pa - pb) / se,
             chi2_sf(((pa - pb) / se) ** 2, 1)))

print('\n=== t=1 的 tam 是否恒为 2 ===')
g1 = defaultdict(int)
for r in S:
    if r['t'] == 1:
        g1[r['tam']] += 1
print('  t=1 的 tam 分布:', dict(g1))

print('\n=== 89a1 的同口径对照（tam=2 层内）===')
E = {}
for fn in ('_c81b.res', '_c84w_clean.res'):
    for ln in open(B + '\\' + fn, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) == 4 and f[0].startswith('-'):
            E.setdefault(int(f[0]), int(f[1]))
tam9 = {}
for fn in ('_tam81.res', '_c84w_tam.res'):
    for ln in open(B + '\\' + fn, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) >= 2 and f[0].startswith('-') and f[1].isdigit():
            tam9[int(f[0])] = int(f[1])
S9 = []
for d, c in E.items():
    if c == 0 or d not in tam9:
        continue
    k = v2(tam9[d])
    S9.append(dict(N=-d, t=dop(-d) + (1 if (-d) % 2 == 0 else 0), tam=tam9[d],
                   odd=1 if v2(c) == k // 2 else 0))
for tm in (2, 8, 32):
    sub = [r for r in S9 if r['tam'] == tm]
    A = [r for r in sub if r['t'] == 1]; Bb = [r for r in sub if r['t'] >= 2]
    if not A or not Bb:
        print('  tam=%-2d t=1 %d / t>=2 %d' % (tm, len(A), len(Bb)))
        continue
    pa = sum(r['odd'] for r in A) / len(A); pb = sum(r['odd'] for r in Bb) / len(Bb)
    print('  tam=%-2d t=1 %.3f(%d)  t>=2 %.3f(%d)  差 %+.3f' % (tm, pa, len(A), pb, len(Bb), pa - pb))