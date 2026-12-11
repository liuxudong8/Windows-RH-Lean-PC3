# -*- coding: utf-8 -*-
"""88d：三层（v2(Δ) × tam × t）对照，三曲线统一口径"""
import math
from collections import Counter, defaultdict

B = r'C:\proj2\_rh14_zeroside'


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


def tsf(n):
    return dop(n) + (1 if n % 2 == 0 else 0)


def pp(s):
    return sum(1 for r in s if r['sha'] % 2 == 1) / len(s)


def ci(s):
    p = pp(s); n = len(s)
    return '%.3f±%.3f(%d)' % (p, 1.96 * math.sqrt(p * (1 - p) / n), n)


def chi2_sf(x):
    return math.erfc(math.sqrt(x / 2))


def load(fn):
    rows = []
    for ln in open(fn, encoding='utf-8'):
        f = ln.strip().split('|')
        if len(f) != 5 or f[1] == '0':
            continue
        d = int(f[0])
        rows.append(dict(d=d, N=-d, tam=int(f[2]), sha=int(f[3]) ** 2, t=tsf(-d),
                         e=min(v2(-d), 4)))
    return rows


for tag, name in (('37', '37a1'), ('43', '43a1'), ('89', '89a1')):
    fn = B + (r'\_c88_all.res' if tag == '37' else r'\_c88%s_all.res' % tag)
    rows = load(fn)
    print('\n########## %s   n=%d' % (name, len(rows)))
    print('  单元格 (v2, tam) → t 分层:')
    num = den = 0.0
    for e in sorted(set(r['e'] for r in rows)):
        for tm in sorted(set(r['tam'] for r in rows if r['e'] == e)):
            cell = [r for r in rows if r['e'] == e and r['tam'] == tm]
            A = [r for r in cell if r['t'] == 1]
            C = [r for r in cell if r['t'] >= 2]
            s = '    v2=%d tam=%2d  n=%4d  ' % (e, tm, len(cell))
            if A:
                s += 't=1 %s  ' % ci(A)
            else:
                s += 't=1 无        '
            if C:
                s += 't>=2 %s' % ci(C)
            print(s)
            if A and C:
                a1 = sum(1 for r in A if r['sha'] % 2); n1 = len(A)
                a2 = sum(1 for r in C if r['sha'] % 2); n2 = len(C)
                Nn = n1 + n2; K = a1 + a2
                num += a1 - n1 * K / Nn
                den += n1 * n2 * K * (Nn - K) / (Nn * Nn * (Nn - 1))
    if den > 0:
        zz = num / math.sqrt(den)
        print('  CMH（v2 × tam 分层）：z=%.2f  p=%.2e  OR=%.3f' % (zz, chi2_sf(zz * zz), math.exp(2 * num / den)))
    # 边际
    A = [r for r in rows if r['t'] == 1]; C = [r for r in rows if r['t'] >= 2]
    pa, pb = pp(A), pp(C)
    se = math.sqrt(pa * (1 - pa) / len(A) + pb * (1 - pb) / len(C))
    print('  边际：t=1 %s  t>=2 %s  %+.3f z=%.2f' % (ci(A), ci(C), pa - pb, (pa - pb) / se))
    print('  tam>1 全体: %s' % ci([r for r in rows if r['tam'] > 1]))