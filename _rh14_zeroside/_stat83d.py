# -*- coding: utf-8 -*-
"""83d：Mantel-Haenszel 分层检验 —— h 奇偶 x Sha 奇偶，按 |D| 十分位分层"""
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
    R.append(dict(N=N, sha=sh, h=h, t=t, h2=v2(h), s2=v2(sh), tam=tam[d]))
R.sort(key=lambda r: r['N'])
N = len(R)
print('N', N)

# 按 |D| 十分位分层
k = 10
strata = [[] for _ in range(k)]
for i, r in enumerate(R):
    strata[min(k - 1, i * k // N)].append(r)

print()
print('=== MH 检验：h 奇(1) vs h 偶(0)  ×  Sha 偶(1) vs 奇(0)，按 |D| 十分位分层 ===')
num = 0.0; den = 0.0
sum_a = 0; sum_E = 0; sum_V = 0
print('  层  |D|范围         N   a   b   c   d    OR')
for i, s in enumerate(strata):
    a = sum(1 for r in s if r['h2'] == 0 and r['s2'] > 0)
    b = sum(1 for r in s if r['h2'] == 0 and r['s2'] == 0)
    cc_ = sum(1 for r in s if r['h2'] > 0 and r['s2'] > 0)
    dd = sum(1 for r in s if r['h2'] > 0 and r['s2'] == 0)
    n = a + b + cc_ + dd
    if n == 0:
        continue
    num += a * dd / n
    den += b * cc_ / n
    sum_a += a
    sum_E += (a + b) * (a + cc_) / n
    sum_V += (a + b) * (cc_ + dd) * (a + cc_) * (b + dd) / (n * n * (n - 1)) if n > 1 else 0
    orr = (a * dd) / (b * cc_) if b * cc_ else float('nan')
    print('  %2d  %5d–%-5d  %4d  %3d %3d %3d %3d   %.2f'
          % (i + 1, s[0]['N'], s[-1]['N'], n, a, b, cc_, dd, orr))
mh = num / den
chi = (abs(sum_a - sum_E) - 0.5) ** 2 / sum_V
print('  MH 合并 OR = %.3f   chi2 = %.2f (1 df)  p ≈ %.2e' % (mh, chi, 0.5 * math.erfc(math.sqrt(chi / 2))))

# 同样做 t 控制：只在 t>=2 内部
print()
print('=== 同一检验，只留 t>=2 的 1018 行（去掉素数 |Δ|）===')
R2 = [r for r in R if r['t'] >= 2]
N2 = len(R2)
str2 = [[] for _ in range(k)]
for i, r in enumerate(R2):
    str2[min(k - 1, i * k // N2)].append(r)
sum_a = sum_E = sum_V = 0
for s in str2:
    a = sum(1 for r in s if r['h2'] <= 1 and r['s2'] > 0)
    b = sum(1 for r in s if r['h2'] <= 1 and r['s2'] == 0)
    cc_ = sum(1 for r in s if r['h2'] > 1 and r['s2'] > 0)
    dd = sum(1 for r in s if r['h2'] > 1 and r['s2'] == 0)
    n = len(s)
    if n < 2:
        continue
    sum_a += a
    sum_E += (a + b) * (a + cc_) / n
    sum_V += (a + b) * (cc_ + dd) * (a + cc_) * (b + dd) / (n * n * (n - 1))
chi2 = (abs(sum_a - sum_E) - 0.5) ** 2 / sum_V
print('  h2<=1 vs h2>1（t>=2 内）：O=%.0f E=%.1f  chi2=%.2f  p ≈ %.2e'
      % (sum_a, sum_E, chi2, 0.5 * math.erfc(math.sqrt(chi2 / 2))))

# 分 t 的 2x2
print()
print('=== 每个 t 内的 2x2（h2 最高档 vs 最低档）===')
for t_ in (1, 2, 3, 4):
    s = [r for r in R if r['t'] == t_]
    if len(s) < 30:
        continue
    lo = [r for r in s if r['h2'] <= t_ - 1]
    hi = [r for r in s if r['h2'] >= t_]
    if not lo or not hi:
        print('  t=%d  低档 N=%-3d P(Sha偶)=%.3f  高档 N=%d（空，t=1 时 h 恒奇）'
              % (t_, len(lo), sum(1 for r in lo if r['s2'] > 0) / len(lo), len(hi)))
        continue
    print('  t=%d  低档 N=%-3d P(Sha偶)=%.3f  高档 N=%-3d P(Sha偶)=%.3f'
          % (t_, len(lo), sum(1 for r in lo if r['s2'] > 0) / len(lo),
             len(hi), sum(1 for r in hi if r['s2'] > 0) / len(hi)))

# Sha 大小与 t 的关系（控制 |D|）
print()
print('=== mean Sha 按 t，控制 |D| 窗口 ===')
for lo, hi in [(512, 2048), (2048, 4096), (4096, 10001)]:
    out = []
    for t_ in (1, 2, 3):
        s = [r for r in R if lo <= r['N'] < hi and r['t'] == t_]
        if len(s) >= 25:
            out.append('t=%d:%.1f(N=%d)' % (t_, sum(r['sha'] for r in s) / len(s), len(s)))
    print('  |D|[%d,%d)  %s' % (lo, hi, '  '.join(out)))

# 奇部斜率表
def ols(xs, ys):
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
    sxx = sum((v - mx) ** 2 for v in xs)
    return None if sxx == 0 else sum((xs[i] - mx) * (ys[i] - my) for i in range(n)) / sxx


print()
print('=== 奇部斜率（控制 log|D|）按 t ===')
for t_ in (1, 2, 3):
    s = [r for r in R if r['t'] == t_]
    b1 = ols([math.log(r['N']) for r in s], [math.log(r['sha']) for r in s])
    res = [math.log(r['sha']) - b1 * math.log(r['N']) for r in s]
    b3 = ols([math.log(r['h'] >> r['h2']) for r in s], res)
    print('  t=%d  N=%-4d  %.3f' % (t_, len(s), b3))