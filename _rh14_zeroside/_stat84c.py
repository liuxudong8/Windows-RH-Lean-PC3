# -*- coding: utf-8 -*-
"""84c：把 84 号要写进文档的数字逐条核准"""
import math
from collections import Counter, defaultdict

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
    R.append(dict(N=N, c=cc, sha=sh, tam=tam[d], t=t, s2=v2(sh),
                  ev=1 if v2(sh) > 0 else 0))
S = [r for r in R if r['t'] == 1]


def chi2_of(rows):
    """rows: [(n, k)]  k = 事件数"""
    tot = sum(n for n, k in rows); kk = sum(k for n, k in rows)
    p = kk / tot
    x = 0.0
    for n, k in rows:
        for o, e in ((k, n * p), (n - k, n * (1 - p))):
            if e > 0:
                x += (o - e) ** 2 / e
    return x, len(rows) - 1


def sf(x, df):
    if df == 1:
        return math.erfc(math.sqrt(x / 2))
    if df == 2:
        return math.exp(-x / 2)
    if df == 3:
        return math.erfc(math.sqrt(x / 2)) + math.sqrt(2 * x / math.pi) * math.exp(-x / 2)
    # 通用：正则化上不完全伽马，级数
    a = df / 2.0; xx = x / 2.0
    if xx < a + 1:
        term = 1.0 / a; total = term; n = 1
        while n < 1000:
            term *= xx / (a + n); total += term
            if abs(term) < 1e-16 * abs(total):
                break
            n += 1
        lower = math.exp(-xx + a * math.log(xx) - math.lgamma(a)) * total
        return max(0.0, 1.0 - lower)
    # 连分式
    tiny = 1e-300
    b = xx + 1 - a; cc_ = 1 / tiny; dd = 1 / b; h = dd
    for i in range(1, 300):
        an = -i * (i - a); b += 2
        dd = an * dd + b; dd = tiny if abs(dd) < tiny else dd
        cc_ = b + an / cc_; cc_ = tiny if abs(cc_) < tiny else cc_
        dd = 1 / dd; de = dd * cc_; h *= de
        if abs(de - 1) < 1e-16:
            break
    return math.exp(-xx + a * math.log(xx) - math.lgamma(a)) * h


def show(name, rows, labels=None):
    x, df = chi2_of(rows)
    print('  %-22s chi2=%6.2f df=%d p=%.4f' % (name, x, df, sf(x, df)))
    return x, df, sf(x, df)


print('=== A  t=1 基底 ===')
print('  N=%d  c 偶 %d  P=%.4f  tam 全 2: %s'
      % (len(S), sum(r['ev'] for r in S), sum(r['ev'] for r in S) / len(S),
         all(r['tam'] == 2 for r in S)))
print('  c 分布', dict(sorted(Counter(r['c'] for r in S).items())))

print()
print('=== B  mod 8 / mod 3 主效应 ===')
g8 = defaultdict(lambda: [0, 0]); g3 = defaultdict(lambda: [0, 0])
for r in S:
    g8[r['N'] % 8][0] += 1; g8[r['N'] % 8][1] += r['ev']
    g3[r['N'] % 3][0] += 1; g3[r['N'] % 3][1] += r['ev']
for lab, g in (('mod 8', g8), ('mod 3', g3)):
    print(' ', lab)
    rows = []
    for k in sorted(g):
        n, e = g[k]
        print('    %-2d N=%-4d P=%.3f' % (k, n, e / n))
        if n >= 12:
            rows.append((n, e))
    show('   chi2', rows)

print()
print('=== C  上下半分别看 mod 8 ===')
lo = [r for r in S if r['N'] < 4096]
hi = [r for r in S if r['N'] >= 4096]
for nm, s in (('|Δ|<4096', lo), ('|Δ|>=4096', hi)):
    print(' ', nm, 'N=%d' % len(s))
    rows = []
    for m in (3, 7):
        ss = [r for r in s if r['N'] % 8 == m]
        print('    mod8=%d N=%-3d P=%.3f meanSha=%.2f' % (m, len(ss), sum(r['ev'] for r in ss) / len(ss),
                                                          sum(r['sha'] for r in ss) / len(ss)))
        rows.append((len(ss), sum(r['ev'] for r in ss)))
    show('   chi2', rows)

print()
print('=== D  四分位（尺寸）===')
Ss = sorted(S, key=lambda r: r['N'])
rows = []
for i in range(4):
    s = Ss[i * len(Ss) // 4:(i + 1) * len(Ss) // 4]
    print('  Q%d  %5d–%-5d N=%-3d P=%.3f meanSha=%6.2f' % (i + 1, s[0]['N'], s[-1]['N'], len(s),
                                                          sum(r['ev'] for r in s) / len(s),
                                                          sum(r['sha'] for r in s) / len(s)))
    rows.append((len(s), sum(r['ev'] for r in s)))
show('  chi2', rows)

print()
print('=== E  mod 8 在控制尺寸后（四分位内）===')
for i in range(4):
    s = Ss[i * len(Ss) // 4:(i + 1) * len(Ss) // 4]
    out = []
    for m in (3, 7):
        ss = [r for r in s if r['N'] % 8 == m]
        if len(ss) >= 8:
            out.append('8=%d:%.2f(%d)' % (m, sum(r['ev'] for r in ss) / len(ss), len(ss)))
    print('  Q%d  %s' % (i + 1, '  '.join(out)))

print()
print('=== F  同一带内 t=1 vs t>=2 ===')
bands = [(4, 512), (512, 1024), (1024, 2048), (2048, 4096), (4096, 6144), (6144, 8192), (8192, 10001)]
signs = 0
for lo_, hi_ in bands:
    a = [r for r in R if lo_ <= r['N'] < hi_ and r['t'] == 1]
    b = [r for r in R if lo_ <= r['N'] < hi_ and r['t'] >= 2]
    if len(a) < 10 or len(b) < 10:
        continue
    pa = sum(r['ev'] for r in a) / len(a); pb = sum(r['ev'] for r in b) / len(b)
    if pa > pb:
        signs += 1
    print('  [%-5d,%-5d)  t1 %.3f(%-3d, Sha%5.1f)  t2+ %.3f(%-4d, Sha%5.1f)  差 %+.3f'
          % (lo_, hi_, pa, len(a), sum(r['sha'] for r in a) / len(a),
             pb, len(b), sum(r['sha'] for r in b) / len(b), pa - pb))
print('  正的带数: %d' % signs)

print()
print('=== G  探索性模数扫描（每类 >=15 行）===')
for m in (5, 7, 11, 13, 16, 20, 24, 28, 40, 44):
    g = defaultdict(lambda: [0, 0])
    for r in S:
        g[r['N'] % m][0] += 1; g[r['N'] % m][1] += r['ev']
    rows = [(n, e) for k, (n, e) in sorted(g.items()) if n >= 15]
    if len(rows) < 2:
        continue
    x, df, p = show('mod %d' % m, rows)

print()
print('=== H  联合：mod8 + 尺寸 二分 ===')
for lo_, hi_ in [(4, 4096), (4096, 10001)]:
    for m in (3, 7):
        ss = [r for r in S if lo_ <= r['N'] < hi_ and r['N'] % 8 == m]
        if len(ss) >= 8:
            print('  |Δ|[%d,%d) mod8=%d  N=%-3d P=%.3f meanSha=%.2f'
                  % (lo_, hi_, m, len(ss), sum(r['ev'] for r in ss) / len(ss),
                     sum(r['sha'] for r in ss) / len(ss)))