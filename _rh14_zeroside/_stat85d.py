# -*- coding: utf-8 -*-
"""85 号：t 效应 vs |Δ| 尺寸的混杂控制（Mantel-Haenszel 分层）"""
import math
from collections import defaultdict
B = r'C:\proj2\_rh14_zeroside'

tam = {}
for fn in ('_tam81.res', '_c84w_tam.res'):
    for ln in open(B + '\\' + fn, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) >= 2 and f[0].startswith('-') and f[1].isdigit():
            tam[int(f[0])] = int(f[1])

R = []
seen = set()
for fn in ('_c81b.res', '_c84w_clean.res'):
    for ln in open(B + '\\' + fn, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) == 4 and f[0].startswith('-'):
            d = int(f[0])
            if d in seen:
                continue
            seen.add(d)
            R.append(dict(d=d, c=int(f[1]), h=int(f[2]), tam=tam.get(d), N=-d, old=(-d <= 10000)))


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


S = [r for r in R if r['c'] > 0 and r['tam']]
for r in S:
    r['t'] = dop(r['N']) + (1 if r['N'] % 2 == 0 else 0)
    r['odd'] = 1 if v2(r['c']) == v2(r['tam']) // 2 else 0

O = [r for r in S if r['old']]
print('|Δ|≤10^4 子样本 %d 行' % len(O))


def mh(data, labA, labB, keyA, keyB, nbins=10, by='N'):
    ds = sorted(data, key=lambda r: r[by])
    strata = defaultdict(list)
    for i, r in enumerate(ds):
        strata[min(nbins - 1, i * nbins // len(ds))].append(r)
    num = den = 0.0
    rows = []
    for s in sorted(strata):
        sub = strata[s]
        A = [r for r in sub if keyA(r)]
        Bb = [r for r in sub if keyB(r)]
        a1 = sum(r['odd'] for r in A); n1 = len(A)
        a2 = sum(r['odd'] for r in Bb); n2 = len(Bb)
        if n1 < 8 or n2 < 8:
            continue
        N = n1 + n2; K = a1 + a2
        e = n1 * K / N
        v = n1 * n2 * K * (N - K) / (N * N * (N - 1))
        if v <= 0:
            continue
        num += a1 - e; den += v
        rows.append((s, n1, a1 / n1, n2, a2 / n2, sub[0][by], sub[-1][by]))
    print('\n  %s 分层（按 |Δ| 十分位）' % labA)
    for s, n1, p1, n2, p2, lo, hi in rows:
        print('    S%-2d %5d–%-5d  %s %5.3f(%d)   %s %5.3f(%d)   差 %+.3f'
              % (s, lo, hi, labA, p1, n1, labB, p2, n2, p1 - p2))
    if den > 0:
        z = num / math.sqrt(den)
        print('  MH 合并: OR=%.3f  chi2=%.2f  z=%.2f  p=%.3g'
              % (math.exp(2 * num / den), z * z, z, math.erfc(abs(z) / math.sqrt(2))))
    return


mh(O, 't=1', 't=2', lambda r: r['t'] == 1, lambda r: r['t'] == 2)
mh(O, 't=1', 't>=2', lambda r: r['t'] == 1, lambda r: r['t'] >= 2)

print('\n=== t 与 |Δ| 的相关（检查混杂来源）===')
for t in (1, 2, 3, 4):
    sub = [r for r in O if r['t'] == t]
    print('  t=%d  N=%-4d  mean|Δ|=%5d  median=%5d  min=%4d'
          % (t, len(sub), sum(r['N'] for r in sub) // len(sub),
             sorted(r['N'] for r in sub)[len(sub) // 2], min(r['N'] for r in sub)))

print('\n=== t=1 vs t=2 在相同 |Δ| 中位切分下 ===')
for lo, hi in ((0, 3000), (3000, 6000), (6000, 10000)):
    a = [r for r in O if r['t'] == 1 and lo < r['N'] <= hi]
    b = [r for r in O if r['t'] == 2 and lo < r['N'] <= hi]
    if len(a) >= 10 and len(b) >= 10:
        pa = sum(r['odd'] for r in a) / len(a); pb = sum(r['odd'] for r in b) / len(b)
        se = math.sqrt(pa * (1 - pa) / len(a) + pb * (1 - pb) / len(b))
        print('  %5d–%-5d  t=1 %.3f(%d)  t=2 %.3f(%d)  差 %+.3f z=%.2f'
              % (lo, hi, pa, len(a), pb, len(b), pa - pb, (pa - pb) / se if se else 0))
    else:
        print('  %5d–%-5d  样本不足 (t=1 %d, t=2 %d)' % (lo, hi, len(a), len(b)))