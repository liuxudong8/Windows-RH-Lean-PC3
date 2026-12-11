# -*- coding: utf-8 -*-
"""84b：在同一 |Δ| 带内比较 t=1 与 t>=2 的 P(Sha 偶)，确认是尺寸还是 t 的结构"""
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

bands = [(4, 512), (512, 1024), (1024, 2048), (2048, 4096),
         (4096, 6144), (6144, 8192), (8192, 10001)]
print('=== 同 |Δ| 带内：t=1 vs t>=2 ===')
print('  带            t=1                        t>=2                      差')
for lo, hi in bands:
    a = [r for r in R if lo <= r['N'] < hi and r['t'] == 1]
    b = [r for r in R if lo <= r['N'] < hi and r['t'] >= 2]
    if len(a) < 8 or len(b) < 8:
        print('  [%d,%d)  样本不足 (t1=%d, t2=%d)' % (lo, hi, len(a), len(b)))
        continue
    pa = sum(r['ev'] for r in a) / len(a)
    pb = sum(r['ev'] for r in b) / len(b)
    print('  [%-5d,%-5d)  P=%.3f (N=%-3d, Sha=%.1f)   P=%.3f (N=%-4d, Sha=%.1f)  %+.3f'
          % (lo, hi, pa, len(a), sum(r['sha'] for r in a) / len(a),
             pb, len(b), sum(r['sha'] for r in b) / len(b), pa - pb))

print()
print('=== 合并：按 |Δ| 二分 × t=1/t>=2 ===')
for lo, hi in [(4, 2048), (2048, 10001)]:
    print('  |Δ| in [%d, %d)' % (lo, hi))
    for lab, cond in (('t=1', lambda r: r['t'] == 1), ('t>=2', lambda r: r['t'] >= 2)):
        s = [r for r in R if lo <= r['N'] < hi and cond(r)]
        print('    %-5s N=%-4d P(偶)=%.3f meanSha=%6.2f mean c=%5.2f'
              % (lab, len(s), sum(r['ev'] for r in s) / len(s),
                 sum(r['sha'] for r in s) / len(s),
                 sum(r['c'] for r in s) / len(s)))

print()
print('=== t=1 内的 mod 8 检验，按 |Δ| 上半/下半分开（看稳定性）===')
for lo, hi in [(4, 4096), (4096, 10001)]:
    s = [r for r in R if lo <= r['N'] < hi and r['t'] == 1]
    print('  |Δ| in [%d,%d)  N=%d' % (lo, hi, len(s)))
    for m in (3, 7):
        ss = [r for r in s if r['N'] % 8 == m]
        if ss:
            print('    mod8=%d N=%-3d P(偶)=%.3f meanSha=%.2f'
                  % (m, len(ss), sum(r['ev'] for r in ss) / len(ss),
                     sum(r['sha'] for r in ss) / len(ss)))

print()
print('=== 2x2 精确检验（Fisher）：|Δ|<4096 内 mod8 3 vs 7 ===')
g = defaultdict(lambda: [0, 0])
for r in R:
    if r['t'] == 1 and r['N'] < 4096:
        g[r['N'] % 8][0 if r['ev'] == 0 else 1] += 1
print('  ', dict(g))
a = g[3][1]; b = g[3][0]; cc_ = g[7][1]; dd = g[7][0]
# Fisher 精确（双尾）
def comb(n, k):
    return math.comb(n, k)


n1 = a + b; n2 = cc_ + dd; K = a + cc_; N = n1 + n2
tot = comb(N, K)
lo = max(0, K - n2); hi = min(K, n1)
p0 = comb(n1, a) * comb(n2, cc_) / tot
pval = 0.0
for x in range(lo, hi + 1):
    p = comb(n1, x) * comb(n2, K - x) / tot
    if p <= p0 + 1e-12:
        pval += p
print('  a=%d b=%d c=%d d=%d  Fisher 双尾 p = %.4f' % (a, b, cc_, dd, pval))

print()
print('=== 总览：各候选因子对 t=1 的 P(Sha 偶) 的解释力 ===')
def dev(rows3):
    """饱和模型的偏差：每类用自己的 p"""
    d = 0.0
    for _, n, k in rows3:
        if n == 0 or k == 0 or k == n:
            continue
        p = k / n
        d += -2 * (k * math.log(p) + (n - k) * math.log(1 - p))
    return d


S = [r for r in R if r['t'] == 1]
Srank = {id(r): i for i, r in enumerate(sorted(S, key=lambda r: r['N']))}
base = dev([('all', len(S), sum(r['ev'] for r in S))])
print('  基准偏差（单一比例）= %.2f' % base)
for name, kf in (('mod8', lambda r: r['N'] % 8), ('mod3', lambda r: r['N'] % 3),
                 ('mod24', lambda r: r['N'] % 24),
                 ('mod12', lambda r: r['N'] % 12),
                 ('|Δ| 四分位', lambda r: Srank[id(r)] * 4 // len(S))):
    g2 = defaultdict(lambda: [0, 0])
    for r in S:
        g2[kf(r)][r['ev']] += 1
    rows = [(k, v[0] + v[1], v[1]) for k, v in sorted(g2.items()) if v[0] + v[1] >= 8]
    d = dev([(k, n, kk) for k, n, kk in rows])
    print('  %-11s 偏差 %.2f → %.2f  减少 %5.2f  参数 %d'
          % (name, base, d, base - d, len(rows) - 1))

print()
print('=== 上半/下半分别比：mod8 与尺寸的相对贡献 ===')
for lo, hi in [(4, 4096), (4096, 10001)]:
    s = [r for r in S if lo <= r['N'] < hi]
    b = dev([('all', len(s), sum(r['ev'] for r in s))])
    g2 = defaultdict(lambda: [0, 0])
    for r in s:
        g2[r['N'] % 8][r['ev']] += 1
    rows = [(k, v[0] + v[1], v[1]) for k, v in g2.items() if v[0] + v[1] >= 8]
    d = dev([(k, n, kk) for k, n, kk in rows])
    print('  |Δ| in [%d,%d)  基准 %.2f  mod8 后 %.2f  减少 %.2f（参数 %d）'
          % (lo, hi, b, d, b - d, len(rows) - 1))