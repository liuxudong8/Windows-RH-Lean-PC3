# -*- coding: utf-8 -*-
"""85：t=1 扩样本到 4×10^4 后的复核"""
import math
from collections import Counter, defaultdict

B = r'C:\proj2\_rh14_zeroside'
tam = {}
for ln in open(B + r'\_tam81.res', encoding='utf-8', errors='ignore'):
    f = ln.strip().split('|')
    if len(f) == 3 and f[0].startswith('-'):
        tam[int(f[0])] = int(f[1])
for ln in open(B + r'\_c84w_tam.res', encoding='utf-8', errors='ignore'):
    f = ln.strip().split('|')
    if len(f) == 2 and f[0].startswith('-'):
        tam[int(f[0])] = int(f[1])

R = []
for ln in open(B + r'\_c84w_clean.res', encoding='utf-8', errors='ignore'):
    f = ln.strip().split('|')
    if len(f) != 4:
        continue
    d = int(f[0]); c = int(f[1]); h = int(f[2])
    t = tam.get(d)
    R.append(dict(d=d, N=-d, c=c, h=h, tam=t, new=(True if -d > 10000 else False)))

print('总行数 %d  |Δ| %d–%d' % (len(R), min(r['N'] for r in R), max(r['N'] for r in R)))
td = Counter(r['tam'] for r in R)
print('Tamagawa 分布:', dict(td), ' (None = 未算到)')
L0 = [r for r in R if r['c'] == 0]
S = [r for r in R if r['c'] > 0]
print('L≠0 %d 行, L=0 %d 行 (%.1f%%)' % (len(S), len(L0), 100 * len(L0) / len(R)))
for r in S:
    r['ev'] = 1 if r['c'] % 2 == 0 else 0
print('P(c 偶) = %.4f (%d/%d)' % (sum(r['ev'] for r in S) / len(S),
                                sum(r['ev'] for r in S), len(S)))
for lab, sub in (('旧 |Δ|≤10^4', [r for r in S if not r['new']]),
                 ('新 |Δ|>10^4', [r for r in S if r['new']])):
    print('  %s  N=%-4d P(c 偶)=%.4f (%d)  mean c=%.2f  max c=%d'
          % (lab, len(sub), sum(r['ev'] for r in sub) / len(sub),
             sum(r['ev'] for r in sub),
             sum(r['c'] for r in sub) / len(sub), max(r['c'] for r in sub)))

# 两半一致性
a = [r for r in S if not r['new']]
b = [r for r in S if r['new']]
pa, pb = sum(r['ev'] for r in a) / len(a), sum(r['ev'] for r in b) / len(b)
se = math.sqrt(pa * (1 - pa) / len(a) + pb * (1 - pb) / len(b))
print('\n两半差 %.4f  标准误 %.4f  z=%.2f' % (pa - pb, se, (pa - pb) / se if se else 0))
p0 = sum(r['ev'] for r in S) / len(S)
se0 = math.sqrt(p0 * (1 - p0) / len(S))
print('合并 P=%.4f  标准误 %.4f  95%%CI [%.3f, %.3f]' % (p0, se0, p0 - 1.96 * se0, p0 + 1.96 * se0))


def chi2_sf(x, df):
    if df == 1:
        return math.erfc(math.sqrt(x / 2))
    if df == 2:
        return math.exp(-x / 2)
    if df == 3:
        return math.erfc(math.sqrt(x / 2)) + math.sqrt(2 * x / math.pi) * math.exp(-x / 2)
    a_ = df / 2.0; xx = x / 2.0
    if xx < a_ + 1:
        term = 1.0 / a_; total = term; n = 1
        while n < 500:
            term *= xx / (a_ + n); total += term
            if abs(term) < 1e-16 * abs(total):
                break
            n += 1
        return max(0.0, 1.0 - math.exp(-xx + a_ * math.log(xx) - math.lgamma(a_)) * total)
    tiny = 1e-300; b_ = xx + 1 - a_; cc = 1 / tiny; dd = 1 / b_; hh = dd
    for i in range(1, 300):
        an = -i * (i - a_); b_ += 2
        dd = an * dd + b_; dd = tiny if abs(dd) < tiny else dd
        cc = b_ + an / cc; cc = tiny if abs(cc) < tiny else cc
        dd = 1 / dd; de = dd * cc; hh *= de
        if abs(de - 1) < 1e-16:
            break
    return math.exp(-xx + a_ * math.log(xx) - math.lgamma(a_)) * hh


def test(name, keyfun, rows_at_least=20):
    g = defaultdict(lambda: [0, 0])
    for r in S:
        g[keyfun(r)][0] += 1
        g[keyfun(r)][1] += r['ev']
    rows = [(k, v[0], v[1]) for k, v in sorted(g.items()) if v[0] >= rows_at_least]
    if len(rows) < 2:
        print('  %-8s 可比类不足' % name)
        return None
    tot = sum(n for _, n, _ in rows); kk = sum(k for _, _, k in rows)
    p = kk / tot; x = 0.0
    for _, n, k in rows:
        for o, e in ((k, n * p), (n - k, n * (1 - p))):
            if e > 0:
                x += (o - e) ** 2 / e
    df = len(rows) - 1
    out = []
    for k, n, k_ in rows:
        out.append('%s:%.3f(%d)' % (k, k_ / n, n))
    print('  %-8s chi2=%5.2f df=%-2d p=%.4f   %s' % (name, x, df, chi2_sf(x, df), '  '.join(out)))
    return x, df


print('\n=== 模数（全部 %d 行）===' % len(S))
test('mod 8', lambda r: r['N'] % 8)
test('mod 3', lambda r: r['N'] % 3)
test('mod 24', lambda r: r['N'] % 24, 25)
test('mod 11', lambda r: r['N'] % 11, 25)
test('mod 5', lambda r: r['N'] % 5)
test('mod 7', lambda r: r['N'] % 7, 25)

print('\n=== mod 8 分半复现 ===')
for lab, sub in (('旧 |Δ|≤10^4', a), ('新 |Δ|>10^4', b)):
    g = defaultdict(lambda: [0, 0])
    for r in sub:
        g[r['N'] % 8][0] += 1
        g[r['N'] % 8][1] += r['ev']
    rows = [(k, v[0], v[1]) for k, v in sorted(g.items()) if v[0] >= 20]
    if len(rows) == 2:
        (k1, n1, e1), (k2, n2, e2) = rows
        print('  %s  mod8=%d: %.3f(%d)  mod8=%d: %.3f(%d)  差 %+.3f'
              % (lab, k1, e1 / n1, n1, k2, e2 / n2, n2, e1 / n1 - e2 / n2))

print('\n=== |Δ| 十分位 ===')
Ss = sorted(S, key=lambda r: r['N'])
for i in range(10):
    s = Ss[i * len(Ss) // 10:(i + 1) * len(Ss) // 10]
    print('  D%-2d  %5d–%-5d N=%-3d P(c 偶)=%.3f' % (i + 1, s[0]['N'], s[-1]['N'], len(s),
                                                    sum(r['ev'] for r in s) / len(s)))

print('\n=== 与 84 号（268 行）对照 ===')
print('  84 号: P=0.4478  mod8[3]=0.504 mod8[7]=0.397 (p=0.080)  mod3 p=0.170')
print('  85 号: P=%.4f  （见上表）' % p0)