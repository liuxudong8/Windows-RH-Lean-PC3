# -*- coding: utf-8 -*-
"""88c：三曲线统一口径下的两格模型对照"""
import math
from collections import Counter

B = r'C:\proj2\_rh14_zeroside'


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


def tsf(n):
    return dop(n) + (1 if n % 2 == 0 else 0)


def pp(s):
    return sum(1 for r in s if r['sha'] % 2 == 1) / len(s)


def ci(s):
    p = pp(s); n = len(s)
    return '%.4f±%.4f(%d)' % (p, 1.96 * math.sqrt(p * (1 - p) / n), n)


def chi2_sf(x):
    return math.erfc(math.sqrt(x / 2))


def load(fn):
    rows = []
    n0 = 0
    for ln in open(fn, encoding='utf-8'):
        f = ln.strip().split('|')
        if len(f) != 5:
            continue
        d = int(f[0])
        if f[1] == '0':
            n0 += 1
            continue
        rows.append(dict(d=d, N=-d, c=int(f[1]), tam=int(f[2]), sha=int(f[3]) ** 2,
                         rb=int(f[4].split(',')[1]), t=tsf(-d)))
    return rows, n0


for tag, name in (('43', '43a1'), ('89', '89a1')):
    rows, n0 = load(B + r'\_c88%s_all.res' % tag)
    print('\n########## %s  （%d 行，L=0 %d，|Δ|≤%d）' % (name, len(rows), n0, max(r['N'] for r in rows)))
    print('  残差最差 %d，非整平方 %d' % (max(r['rb'] for r in rows), sum(1 for r in rows if r['rb'] > -80)))
    print('  tam:', dict(sorted(Counter(r['tam'] for r in rows).items())))
    s1 = [r for r in rows if r['tam'] == 1]
    s2 = [r for r in rows if r['tam'] > 1]
    print('  tam=1 : %s' % (ci(s1) if s1 else '无'))
    print('  tam>1 : %s' % ci(s2))
    r0 = pp(s2)
    print('  t=1 里 tam=1 占比 %.3f ; t>=2 里 %.3f' % (
        len([r for r in rows if r['t'] == 1 and r['tam'] == 1]) / max(1, len([r for r in rows if r['t'] == 1])),
        len([r for r in rows if r['t'] >= 2 and r['tam'] == 1]) / max(1, len([r for r in rows if r['t'] >= 2]))))
    print('  边际 t=1 %s  t>=2 %s' % (ci([r for r in rows if r['t'] == 1]), ci([r for r in rows if r['t'] >= 2])))
    print('  %-4s %-6s %-7s %-16s %-10s %s' % ('t', 'n', 'f1', '观测', '预测', '差'))
    for t in sorted(set(r['t'] for r in rows)):
        s = [r for r in rows if r['t'] == t]
        f1 = len([r for r in s if r['tam'] == 1]) / len(s)
        pred = f1 + (1 - f1) * r0
        print('  %-4d %-6d %-7.3f %-16.4f %-10.4f %+.4f' % (t, len(s), f1, pp(s), pred, pp(s) - pred))
    # CMH by tam
    num = den = 0.0
    for tm in sorted(set(r['tam'] for r in rows)):
        A = [r for r in rows if r['tam'] == tm and r['t'] == 1]
        Bb = [r for r in rows if r['tam'] == tm and r['t'] >= 2]
        if not A or not Bb:
            continue
        a1 = sum(1 for r in A if r['sha'] % 2); n1 = len(A)
        a2 = sum(1 for r in Bb if r['sha'] % 2); n2 = len(Bb)
        Nn = n1 + n2; K = a1 + a2
        num += a1 - n1 * K / Nn
        den += n1 * n2 * K * (Nn - K) / (Nn * Nn * (Nn - 1))
        print('    层 tam=%2d: %.3f(%d) vs %.3f(%d)  %+.3f' % (tm, a1 / n1, n1, a2 / n2, n2, a1 / n1 - a2 / n2))
    if den > 0:
        zz = num / math.sqrt(den)
        print('  CMH z=%.2f p=%.2e' % (zz, chi2_sf(zz * zz)))