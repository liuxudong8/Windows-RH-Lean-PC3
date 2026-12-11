# -*- coding: utf-8 -*-
"""85 号主统计：按 tam 分层后的 c 奇偶结构"""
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
            R.append(dict(d=d, c=int(f[1]), h=int(f[2]), tam=tam.get(d)))
for r in R:
    r['N'] = -r['d']
    r['ev'] = 1 if (r['c'] > 0 and r['c'] % 2 == 0) else 0

S = [r for r in R if r['c'] > 0 and r['tam']]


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


def dop(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        if n == 0:
            break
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
    s = dop(n)
    if n % 2 == 0:
        s += 1
    return s


for r in S:
    r['t'] = tsf(r['N'])

print('=== 旧样本 1507 行的 (t, tam) 交叉表：P(c 偶) ===')
print('  %-6s %-6s %-6s %-7s %s' % ('t', 'tam', 'N', 'P(c偶)', '说明'))
g = defaultdict(lambda: [0, 0])
for r in S:
    g[(r['t'], r['tam'])][0] += 1
    g[(r['t'], r['tam'])][1] += r['ev']
for k in sorted(g):
    n, e = g[k]
    note = 'tam≥8 强制偶' if k[1] >= 8 else ''
    print('  %-6d %-6d %-6d %-7.3f %s' % (k[0], k[1], n, e / n, note))

print('\n=== 严格同口径（tam=2，c²=Sha）===')
T2 = [r for r in S if r['tam'] == 2]
a = [r for r in T2 if r['t'] == 1]
b = [r for r in T2 if r['t'] >= 2]
for lab, sub in (('t=1', a), ('t≥2', b)):
    print('  %-5s N=%-4d P(Sha 偶)=%.4f (%d)  mean|Δ|=%d'
          % (lab, len(sub), sum(r['ev'] for r in sub) / len(sub),
             sum(r['ev'] for r in sub), sum(r['N'] for r in sub) // len(sub)))
pa, pb = sum(r['ev'] for r in a) / len(a), sum(r['ev'] for r in b) / len(b)
se = math.sqrt(pa * (1 - pa) / len(a) + pb * (1 - pb) / len(b))
x2 = (pa - pb) ** 2 / (se ** 2)
print('  差 %+.4f  se %.4f  z=%.2f  chi2=%.2f  p=%.3g' % (pa - pb, se, (pa - pb) / se, x2, chi2_sf(x2, 1)))

print('\n=== tam=2 内按 t 分布 ===')
g = defaultdict(lambda: [0, 0])
for r in T2:
    g[r['t']][0] += 1
    g[r['t']][1] += r['ev']
for k in sorted(g):
    n, e = g[k]
    if n >= 15:
        print('  t=%d  N=%-4d P(Sha 偶)=%.3f' % (k, n, e / n))

print('\n=== tam=2, t≥2 内部：|Δ| 四分位 ===')
bb = sorted(b, key=lambda r: r['N'])
for i in range(4):
    s = bb[i * len(bb) // 4:(i + 1) * len(bb) // 4]
    print('  Q%d  %5d–%-5d N=%-3d P=%.3f' % (i + 1, s[0]['N'], s[-1]['N'], len(s),
                                             sum(r['ev'] for r in s) / len(s)))

print('\n=== t=1（944 行）的 |Δ| 十分位（已在上一步：无趋势）===')
print('\n=== 强制偶数校验 ===')
for tt in (8, 32):
    sub = [r for r in S if r['tam'] == tt]
    print('  tam=%-2d N=%-4d c 偶占比 %.4f  (应=1)' % (tt, len(sub), sum(r['ev'] for r in sub) / len(sub)))
print('\n== L=0 比例 ==')
for lab, sub in (('t=1 全样本', [r for r in R if tsf(r['N']) == 1])):
    print('  %s N=%d, L=0 %d (%.1f%%)' % (lab, len(sub), sum(1 for r in sub if r['c'] == 0),
                                          100 * sum(1 for r in sub if r['c'] == 0) / len(sub)))
print('\ntam=2, t≥2 的 N 占 t≥2 全体的 %.0f%%'
      % (100 * len(b) / len([r for r in S if r['t'] >= 2])))