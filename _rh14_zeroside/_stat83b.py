# -*- coding: utf-8 -*-
"""83b：2-部结构是否独立 —— has2(Sha) x h2 列联表"""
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
    R.append(dict(N=N, c=cc, h=h, sha=sh, t=t, h2=v2(h), s2=v2(sh)))

print('=== 1. h2 与 v2(Sha) 的关系（|D|>=512，控制窗口）===')
for lo, hi in [(512, 2048), (2048, 4096), (4096, 10001), (512, 10001)]:
    s = [r for r in R if lo <= r['N'] < hi]
    print(' |D| in [%d,%d) N=%d' % (lo, hi, len(s)))
    tab = defaultdict(lambda: [0, 0])
    for r in s:
        k = min(r['h2'], 4)
        tab[k][0 if r['s2'] == 0 else 1] += 1
    for k in sorted(tab):
        a, b = tab[k]
        print('   h2=%d  Sha奇=%-4d Sha偶=%-4d  P(Sha偶)=%.3f' % (k, a, b, b / (a + b)))
    # 卡方
    tot = len(s)
    ev = sum(1 for r in s if r['s2'] > 0) / tot
    chi = 0.0
    for k in sorted(tab):
        a, b = tab[k]
        nk = a + b
        for obs, ex in ((a, nk * (1 - ev)), (b, nk * ev)):
            if ex > 0:
                chi += (obs - ex) ** 2 / ex
    print('   卡方(独立)=%.2f  自由度=%d  期望偶比例=%.3f' % (chi, len(tab) - 1, ev))

print()
print('=== 2. 4-秩（has4: h2>t-1）x Sha 的 2-部 ===')
for lo, hi in [(512, 2048), (2048, 4096), (4096, 10001)]:
    s = [r for r in R if lo <= r['N'] < hi]
    print(' |D| in [%d,%d)' % (lo, hi))
    for h4 in (0, 1):
        ss = [r for r in s if (1 if r['h2'] > r['t'] - 1 else 0) == h4]
        if not ss:
            continue
        print('   has4=%d N=%-4d P(Sha偶)=%.3f  mean v2(Sha)=%.3f  mean Sha=%.2f'
              % (h4, len(ss), sum(1 for r in ss if r['s2'] > 0) / len(ss),
                 sum(r['s2'] for r in ss) / len(ss), sum(r['sha'] for r in ss) / len(ss)))

print()
print('=== 3. Sha 的 2-部 vs 奇部（均值按 v2(Sha) 分组看 |D|）===')
for s2 in (0, 2, 4, 6):
    s = [r for r in R if r['s2'] == s2]
    if len(s) < 5:
        continue
    print('  v2(Sha)=%d N=%-4d mean|D|=%.0f  mean Sha=%.1f  mean h=%.1f  mean h2=%.2f'
          % (s2, len(s), sum(r['N'] for r in s) / len(s), sum(r['sha'] for r in s) / len(s),
             sum(r['h'] for r in s) / len(s), sum(r['h2'] for r in s) / len(s)))

print()
print('=== 4. 若 Sha 只随 h 的总大小走：分 h2 固定后 log h_odd 斜率 ===')
print('  （回归 log Sha ~ log N + log h_odd，分别在各 h2 层内）')
import statistics


def ols(xs, ys):
    n = len(xs)
    mx = sum(xs) / n; my = sum(ys) / n
    sxx = sum((v - mx) ** 2 for v in xs)
    if sxx == 0:
        return None, None
    b = sum((xs[i] - mx) * (ys[i] - my) for i in range(n)) / sxx
    return b, my - b * mx


for h2 in (0, 1, 2, 3):
    s = [r for r in R if r['h2'] == h2 and r['N'] >= 512]
    if len(s) < 60:
        continue
    b1, _ = ols([math.log(r['N']) for r in s], [math.log(r['sha']) for r in s])
    res = []
    for r in s:
        res.append((math.log(r['N']), math.log(r['sha']) - b1 * math.log(r['N']),
                    math.log(r['h'] >> h2)))
    b2, _ = ols([v[0] for v in res], [v[1] for v in res])
    # 再看 log h_odd 单独
    b3, _ = ols([v[2] for v in res], [v[1] for v in res])
    print('   h2=%d N=%-4d 残差对 log h_odd 斜率 = %+.3f' % (h2, len(s), b3))