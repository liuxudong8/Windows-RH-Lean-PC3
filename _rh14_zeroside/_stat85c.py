# -*- coding: utf-8 -*-
"""85 号主统计（定稿口径）：用 v2(c) 恢复全部行的 Sha 2-奇偶"""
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


def tsf(n):
    return dop(n) + (1 if n % 2 == 0 else 0)


def chi2_sf(x, df):
    if df == 1:
        return math.erfc(math.sqrt(x / 2))
    if df == 2:
        return math.exp(-x / 2)
    if df == 3:
        return math.erfc(math.sqrt(x / 2)) + math.sqrt(2 * x / math.pi) * math.exp(-x / 2)
    a_ = df / 2.0; xx = x / 2.0
    if xx < a_ + 1:
        term = 1.0 / a_; tot = term; n = 1
        while n < 500:
            term *= xx / (a_ + n); tot += term
            if abs(term) < 1e-16 * abs(tot):
                break
            n += 1
        return max(0.0, 1.0 - math.exp(-xx + a_ * math.log(xx) - math.lgamma(a_)) * tot)
    tiny = 1e-300; b_ = xx + 1 - a_; cc = 1 / tiny; dd = 1 / b_; hh = dd
    for i in range(1, 300):
        an = -i * (i - a_); b_ += 2
        dd = an * dd + b_; dd = tiny if abs(dd) < tiny else dd
        cc = b_ + an / cc; cc = tiny if abs(cc) < tiny else cc
        dd = 1 / dd; de = dd * cc; hh *= de
        if abs(de - 1) < 1e-16:
            break
    return math.exp(-xx + a_ * math.log(xx) - math.lgamma(a_)) * hh


S = [r for r in R if r['c'] > 0 and r['tam']]
for r in S:
    r['t'] = tsf(r['N'])
    k = v2(r['tam'])
    r['need'] = k // 2
    r['odd'] = 1 if v2(r['c']) == r['need'] else 0
    r['sq'] = 1 if (2 * r['c'] * r['c'] % r['tam'] == 0 and
                    int(round((2 * r['c'] * r['c'] // r['tam']) ** .5)) ** 2 == 2 * r['c'] * r['c'] // r['tam']) else 0

print('样本: %d 行 (L≠0 且有 tam)   |Δ| %d–%d' % (len(S), min(r['N'] for r in S), max(r['N'] for r in S)))
print('Sha=c²/(tam/2) 全为整平方: %d / %d' % (sum(r['sq'] for r in S), len(S)))
bad = [r for r in S if not r['sq']]
if bad:
    print('  异常行:', [(r['d'], r['c'], r['tam']) for r in bad[:6]])

print('\n=== 表1  全部样本 P(Sha 奇) 按 t ===')
print('  t     N     P(Sha奇)   <-- 2-rank(Cl)=t-1')
g = defaultdict(lambda: [0, 0])
for r in S:
    g[r['t']][0] += 1
    g[r['t']][1] += r['odd']
for k in sorted(g):
    n, e = g[k]
    if n >= 10:
        print('  %-4d %-5d %.3f' % (k, n, e / n))
tot_n = sum(v[0] for v in g.values()); tot_e = sum(v[1] for v in g.values())
print('  全体  %-5d %.3f' % (tot_n, tot_e / tot_n))

print('\n=== 表2  按 tam 分层的 P(v2(c)=v2(tam)/2) ===')
g = defaultdict(lambda: [0, 0])
for r in S:
    g[r['tam']][0] += 1
    g[r['tam']][1] += r['odd']
for k in sorted(g):
    n, e = g[k]
    print('  tam=%-2d N=%-4d P(Sha奇)=%.3f' % (k, n, e / n))

print('\n=== 表3  t × tam 的 N（看格子是否健康）===')
g = defaultdict(int)
for r in S:
    g[(r['t'], r['tam'])] += 1
for k in sorted(g):
    print('  t=%d tam=%-2d N=%d' % (k[0], k[1], g[k]))

print('\n=== 表4  Cochran-Armitage 趋势检验（t=1..4）===')
xs = []; ns = []; es = []
for t in (1, 2, 3, 4):
    sub = [r for r in S if r['t'] == t]
    xs.append(t); ns.append(len(sub)); es.append(sum(r['odd'] for r in sub))
Nn = sum(ns); E = sum(es); pbar = E / Nn
num = sum(n * (e / n - pbar) * (x - sum(x * n2 for x, n2 in zip(xs, ns)) / Nn) for x, n, e in zip(xs, ns, es))
den = pbar * (1 - pbar) * sum(n * (x - sum(x * n2 for x, n2 in zip(xs, ns)) / Nn) ** 2 for x, n in zip(xs, ns))
z = num / math.sqrt(den)
print('  z=%.2f  chi2=%.2f  p=%.3g  (趋势: 随 t 上升)' % (z, z * z, chi2_sf(z * z, 1)))

print('\n=== 表5  只用 |Δ|≤10^4（去掉扩样的尺寸混淆）===')
O = [r for r in S if r['old']]
g = defaultdict(lambda: [0, 0])
for r in O:
    g[r['t']][0] += 1
    g[r['t']][1] += r['odd']
for k in sorted(g):
    n, e = g[k]
    if n >= 10:
        print('  t=%-2d N=%-4d P(Sha奇)=%.3f' % (k, n, e / n))
a = [r for r in O if r['t'] == 1]; b = [r for r in O if r['t'] >= 2]
pa, pb = sum(r['odd'] for r in a) / len(a), sum(r['odd'] for r in b) / len(b)
se = math.sqrt(pa * (1 - pa) / len(a) + pb * (1 - pb) / len(b))
print('  t=1 vs t≥2: %.3f vs %.3f  差 %+.3f se %.3f z=%.2f p=%.3g'
      % (pa, pb, pa - pb, se, (pa - pb) / se, chi2_sf((pa - pb) ** 2 / se ** 2, 1)))

print('\n=== 表6  t=1 扩样部分一致性（Sha 奇）===')
for lab, sub in (('旧 ≤10^4', [r for r in S if r['t'] == 1 and r['old']]),
                 ('新 >10^4', [r for r in S if r['t'] == 1 and not r['old']])):
    print('  %s N=%-4d P(Sha奇)=%.4f (%d)' % (lab, len(sub),
                                               sum(r['odd'] for r in sub) / len(sub),
                                               sum(r['odd'] for r in sub)))
aa = [r for r in S if r['t'] == 1 and r['old']]
bb = [r for r in S if r['t'] == 1 and not r['old']]
pa, pb = sum(r['odd'] for r in aa) / len(aa), sum(r['odd'] for r in bb) / len(bb)
se = math.sqrt(pa * (1 - pa) / len(aa) + pb * (1 - pb) / len(bb))
print('  z=%.2f' % ((pa - pb) / se))

print('\n=== 表7  t=1 内部：模数与尺寸 ===')


def test(name, keyfun, rows_at_least=20, data=None):
    data = S if data is None else data
    d1 = [r for r in data if r['t'] == 1]
    g = defaultdict(lambda: [0, 0])
    for r in d1:
        g[keyfun(r)][0] += 1
        g[keyfun(r)][1] += r['odd']
    rows = [(k, v[0], v[1]) for k, v in sorted(g.items()) if v[0] >= rows_at_least]
    if len(rows) < 2:
        print('  %-7s 可比类不足' % name)
        return
    T = sum(n for _, n, _ in rows); K = sum(k for _, _, k in rows); p = K / T
    x = sum((o - e) ** 2 / e for _, n, k in rows for o, e in ((k, n * p), (n - k, n * (1 - p))) if e > 0)
    df = len(rows) - 1
    print('  %-7s chi2=%5.2f df=%-2d p=%.4f   %s' % (name, x, df, chi2_sf(x, df),
                                                   '  '.join('%s:%.3f(%d)' % (k, k_ / n, n) for k, n, k_ in rows)))


test('mod 8', lambda r: r['N'] % 8)
test('mod 3', lambda r: r['N'] % 3)
test('mod 24', lambda r: r['N'] % 24, 25)
test('mod 11', lambda r: r['N'] % 11, 25)
test('mod 5', lambda r: r['N'] % 5)
test('mod 7', lambda r: r['N'] % 7, 25)

t1 = sorted([r for r in S if r['t'] == 1], key=lambda r: r['N'])
print('\n  t=1 十分位:')
for i in range(10):
    s = t1[i * len(t1) // 10:(i + 1) * len(t1) // 10]
    print('    D%-2d %5d–%-5d N=%-3d P=%.3f' % (i + 1, s[0]['N'], s[-1]['N'], len(s),
                                               sum(r['odd'] for r in s) / len(s)))

print('\n=== 表8  t≥2 内部：尺寸是否解释掉 t 效应 ===')
for t in (2, 3):
    sub = sorted([r for r in S if r['t'] == t], key=lambda r: r['N'])
    out = []
    for i in range(4):
        s = sub[i * len(sub) // 4:(i + 1) * len(sub) // 4]
        out.append('Q%d:%.3f(%d)' % (i + 1, sum(r['odd'] for r in s) / len(s), len(s)))
    print('  t=%d  %s' % (t, '  '.join(out)))

print('\n=== 表9  L=0 比例 ===')
for lab, sub in (('全体', R), ('|Δ|≤10^4', [r for r in R if r['old']]),
                 ('|Δ|>10^4', [r for r in R if not r['old']])):
    z = sum(1 for r in sub if r['c'] == 0)
    print('  %-10s N=%-4d L=0 %-4d (%.1f%%)' % (lab, len(sub), z, 100 * z / len(sub)))