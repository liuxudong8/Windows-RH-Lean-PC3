# -*- coding: utf-8 -*-
"""86 号定稿统计：43a1，用统一的 v2 解码"""
import math
from collections import defaultdict

B = r'C:\proj2\_rh14_zeroside'

rows = {}
for i in (1, 2, 3, 4):
    for ln in open(B + r'\_c86_%d.res' % i, encoding='utf-8', errors='ignore'):
        s = ln.strip()
        if not s or s.startswith('#'):
            continue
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
    if df == 3:
        return math.erfc(math.sqrt(x / 2)) + math.sqrt(2 * x / math.pi) * math.exp(-x / 2)
    a = df / 2.0; xx = x / 2.0
    if xx < a + 1:
        term = 1.0 / a; total = term; n = 1
        while n < 500:
            term *= xx / (a + n); total += term
            if abs(term) < 1e-16 * abs(total):
                break
            n += 1
        return max(0.0, 1.0 - math.exp(-xx + a * math.log(xx) - math.lgamma(a)) * total)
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


ALL = []
for d, (c, h, res) in rows.items():
    ALL.append(dict(d=d, N=-d, c=c, h=h, res=res,
                    t=dop(-d) + (1 if (-d) % 2 == 0 else 0), tam=tam.get(d)))
S = [r for r in ALL if r['c'] > 0 and r['tam']]
for r in S:
    k = v2(r['tam'])
    num = r['c'] ** 2 * (1 if k % 2 == 0 else 2)
    r['den'] = r['tam']
    r['sha'] = num // r['den'] if num % r['den'] == 0 else None
    r['odd'] = 1 if (r['sha'] is not None and v2(r['c']) == k // 2) else 0
    r['ok2'] = 1 if (r['sha'] is not None and int(round(r['sha'] ** .5)) ** 2 == r['sha']) else 0

print('总行 %d  L≠0 且有 tam: %d  L=0: %d (%.1f%%)'
      % (len(ALL), len(S), len(ALL) - len(S), 100 * (len(ALL) - len(S)) / len(ALL)))
print('统一解码 Sha=c²·2^(v2(tam) mod 2)/tam 为整平方: %d / %d' % (sum(r['ok2'] for r in S), len(S)))
bad = [r for r in S if not r['ok2']]
if bad:
    print('  反例:', [(r['d'], r['c'], r['tam']) for r in bad[:8]])

print('\n=== 表1  tam 分布与两分支 ===')
g = defaultdict(lambda: [0, 0, 0])
for r in S:
    k = v2(r['tam'])
    g[r['tam']][0] += 1
    g[r['tam']][1] += k % 2
    g[r['tam']][2] += r['odd']
for t in sorted(g):
    n, ko, od = g[t]
    print('  tam=%-3d v2=%d  N=%-4d  %s  P(Sha 奇)=%.3f'
          % (t, v2(t), n, '奇->2c²/tam' if v2(t) % 2 else '偶->c²/tam ', od / n))

print('\n=== 表2  P(Sha 奇) 按 t（43a1，解码已修正）===')
g = defaultdict(lambda: [0, 0])
for r in S:
    g[r['t']][0] += 1
    g[r['t']][1] += r['odd']
for k in sorted(g):
    n, e = g[k]
    if n >= 10:
        print('  t=%-2d  N=%-4d  P(Sha 奇)=%.3f' % (k, n, e / n))

T1 = [r for r in S if r['t'] == 1]
T2 = [r for r in S if r['t'] >= 2]
p1 = sum(r['odd'] for r in T1) / len(T1)
p2 = sum(r['odd'] for r in T2) / len(T2)
se = math.sqrt(p1 * (1 - p1) / len(T1) + p2 * (1 - p2) / len(T2))
z = (p1 - p2) / se
print('\n  t=1 : %.4f (n=%d)   t>=2: %.4f (n=%d)   差 %+.4f  z=%.2f  p=%.3g'
      % (p1, len(T1), p2, len(T2), p1 - p2, z, chi2_sf(z * z, 1)))

print('\n=== 表3  |Δ| 十分位 MH ===')


def mh(data):
    ds = sorted(data, key=lambda r: r['N'])
    strata = defaultdict(list)
    for i, r in enumerate(ds):
        strata[min(9, i * 10 // len(ds))].append(r)
    num = den = 0.0
    out = []
    for s in sorted(strata):
        sub = strata[s]
        A = [r for r in sub if r['t'] == 1]; Bb = [r for r in sub if r['t'] >= 2]
        if len(A) < 8 or len(Bb) < 8:
            continue
        a1 = sum(r['odd'] for r in A); n1 = len(A)
        a2 = sum(r['odd'] for r in Bb); n2 = len(Bb)
        N = n1 + n2; K = a1 + a2
        e = n1 * K / N; v = n1 * n2 * K * (N - K) / (N * N * (N - 1))
        if v <= 0:
            continue
        num += a1 - e; den += v
        out.append((s, n1, a1 / n1, n2, a2 / n2, sub[0]['N'], sub[-1]['N']))
    for s, n1, q1, n2, q2, lo, hi in out:
        print('    S%-2d %4d–%-5d  t=1 %.3f(%d)  t>=2 %.3f(%d)  差 %+.3f'
              % (s, lo, hi, q1, n1, q2, n2, q1 - q2))
    zz = num / math.sqrt(den)
    print('  MH: OR=%.3f chi2=%.2f z=%.2f p=%.3g'
          % (math.exp(2 * num / den), zz * zz, zz, math.erfc(abs(zz) / math.sqrt(2))))


mh(S)

print('\n=== 表4  t=1 内部（273 行）===')
g = defaultdict(list)
for r in T1:
    g[r['N'] % 8].append(r)
for m in sorted(g):
    s = g[m]
    if len(s) >= 20:
        print('  mod8=%d N=%-4d P(Sha 奇)=%.3f' % (m, len(s), sum(r['odd'] for r in s) / len(s)))
rr = [(len(g[m]), sum(r['odd'] for r in g[m])) for m in (3, 7) if len(g[m]) >= 20]
T = sum(n for n, _ in rr); K = sum(k for _, k in rr); pp = K / T
x = sum((k - n * pp) ** 2 / (n * pp) + ((n - k) - n * (1 - pp)) ** 2 / (n * (1 - pp)) for n, k in rr)
print('  mod8 chi2=%.2f p=%.4f' % (x, chi2_sf(x, 1)))
t1s = sorted(T1, key=lambda r: r['N'])
for i in range(4):
    s = t1s[i * len(t1s) // 4:(i + 1) * len(t1s) // 4]
    print('  Q%d %4d–%-5d N=%-3d P=%.3f' % (i + 1, s[0]['N'], s[-1]['N'], len(s),
                                            sum(r['odd'] for r in s) / len(s)))

print('\n=== 表5  t=2 / t=3 内部按 |Δ| 四分位 ===')
for t in (2, 3):
    sub = sorted([r for r in S if r['t'] == t], key=lambda r: r['N'])
    out = []
    for i in range(4):
        s = sub[i * len(sub) // 4:(i + 1) * len(sub) // 4]
        out.append('Q%d:%.3f(%d)' % (i + 1, sum(r['odd'] for r in s) / len(s), len(s)))
    print('  t=%d  %s' % (t, '  '.join(out)))

print('\n=== 判据 ===')
print('  89a1: t=1 0.5572 (944)  t>=2 0.7268 (1060)  差 +0.170  z=+5.1')
print('  43a1: t=1 %.4f (%d)  t>=2 %.4f (%d)  差 %+.4f  z=%.2f'
      % (p1, len(T1), p2, len(T2), p1 - p2, z))