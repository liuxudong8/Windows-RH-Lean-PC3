# -*- coding: utf-8 -*-
"""83 号：把 h 拆成 2-部与奇部，在同 genus 层内看 Sha 跟谁走
   stratum = (t, |D| mod 8)，t = 素判别式个数，2-秩 = t-1
   控制 log|D| 后做偏相关
"""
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


def distinct_odd_primes(n):
    n = abs(n)
    while n % 2 == 0:
        n //= 2
    k = 0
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


def v2(n):
    return (n & -n).bit_length() - 1


rows = []
for d, (cc, h) in c.items():
    if cc == 0:
        continue
    N = -d
    t = (1 if N % 2 == 0 else 0) + distinct_odd_primes(N)
    sh = 2 * cc * cc // tam[d]
    s2 = v2(sh)
    h2 = v2(h)
    rows.append(dict(d=d, N=N, c=cc, h=h, tamt=tam[d], sha=sh, t=t,
                     h2=h2, hodd=h >> h2, s2=s2, sh2=1 << s2, shodd=sh >> s2,
                     has4=1 if h2 > t - 1 else 0,
                     extra=h2 - (t - 1)))

print('rows', len(rows))
print('t dist', sorted(Counter(r['t'] for r in rows).items()))
print('has4 (= h2>t-1) 行数:', sum(r['has4'] for r in rows),
      ' 4-秩>=1 占比 %.3f' % (sum(r['has4'] for r in rows) / len(rows)))
print('8-秩>=1 (h2>t) 行数:', sum(1 for r in rows if r['h2'] > r['t']))
print('v2(Sha) dist', sorted(Counter(r['s2'] for r in rows).items()))
print()


def rank(v):
    n = len(v)
    s = sorted(range(n), key=lambda i: v[i])
    r = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and v[s[j + 1]] == v[s[i]]:
            j += 1
        avg = (i + j) / 2.0
        for k in range(i, j + 1):
            r[s[k]] = avg
        i = j + 1
    return r


def spear(x, y):
    n = len(x)
    if n < 8:
        return None
    rx, ry = rank(x), rank(y)
    mx = sum(rx) / n; my = sum(ry) / n
    num = sum((rx[i] - mx) * (ry[i] - my) for i in range(n))
    den = math.sqrt(sum((v - mx) ** 2 for v in rx) * sum((v - my) ** 2 for v in ry))
    return num / den if den else None


def partial(x, y, z):
    rxy, rxz, ryz = spear(x, y), spear(x, z), spear(y, z)
    if None in (rxy, rxz, ryz):
        return None
    den = math.sqrt((1 - rxz ** 2) * (1 - ryz ** 2))
    return (rxy - rxz * ryz) / den if den else None


# ---- A. 全样本：Sha 与 h 的哪一部分相关
print('=== A 全样本 1328 行（|D| 混杂未控）===')
for lab, get in [('log h', lambda r: math.log(r['h'])),
                 ('h2 (2-部指数)', lambda r: r['h2']),
                 ('log h_odd', lambda r: math.log(r['hodd'])),
                 ('t (2-秩+1)', lambda r: r['t']),
                 ('extra=h2-(t-1)', lambda r: r['extra']),
                 ('log|D|', lambda r: math.log(r['N']))]:
    print('  rho(Sha, %-16s) = %+.3f' % (lab, spear([r['sha'] for r in rows], [get(r) for r in rows])))

# ---- B. 控制 log|D|
print()
print('=== B 控制 log|D| 的偏相关（全 1328 行）===')
z = [math.log(r['N']) for r in rows]
for lab, get in [('log h', lambda r: math.log(r['h'])),
                 ('h2', lambda r: r['h2']),
                 ('log h_odd', lambda r: math.log(r['hodd'])),
                 ('extra', lambda r: r['extra'])]:
    print('  partial(Sha, %-12s | log|D|) = %+.3f'
          % (lab, partial([r['sha'] for r in rows], [get(r) for r in rows], z)))

# ---- C. 层内：stratum = (t, |D| mod 8)
print()
print('=== C 同层内（t, |D| mod 8），层内偏相关再合并 ===')
strat = defaultdict(list)
for r in rows:
    strat[(r['t'], r['N'] % 8)].append(r)

sums = defaultdict(float); cnts = defaultdict(int)
tabC = []
for key in sorted(strat, key=lambda k: (-len(strat[k]), k)):
    s = strat[key]
    if len(s) < 40:
        continue
    zz = [math.log(r['N']) for r in s]
    a = partial([r['sha'] for r in s], [r['h2'] for r in s], zz)
    b = partial([r['sha'] for r in s], [math.log(r['hodd']) for r in s], zz)
    tabC.append([str(key[0]), str(key[1]), str(len(s)),
                 '%.2f' % (sum(r['sha'] for r in s) / len(s)),
                 '%+.3f' % a if a else '—', '%+.3f' % b if b else '—'])
    for nm, v in (('h2', a), ('hodd', b)):
        if v:
            sums[nm] += v * len(s); cnts[nm] += len(s)
for nm in ('h2', 'hodd'):
    print('  加权平均 partial(Sha,%s|log|D|,层) = %+.3f  (N=%d)' % (nm, sums[nm] / cnts[nm], cnts[nm]))

# ---- D. 4-秩情形交叉表
print()
print('=== D 按 has4 分组的 Sha 均值（控制 |D| 窗口）===')
for lo, hi in [(0, 1024), (1024, 4096), (4096, 10001)]:
    print('  |D| in [%d,%d)' % (lo, hi))
    for h4 in (0, 1):
        s = [r for r in rows if lo <= r['N'] < hi and r['has4'] == h4]
        if not s:
            continue
        print('    has4=%d N=%-4d mean Sha=%7.2f  mean h=%6.2f  median Sha=%6.1f'
              % (h4, len(s), sum(r['sha'] for r in s) / len(s),
                 sum(r['h'] for r in s) / len(s),
                 sorted(r['sha'] for r in s)[len(s) // 2]))

# ---- E. 是否 h_odd 才是那个负相关的来源：按 h 的 2-部固定再看
print()
print('=== E 固定 t 与 has4，再看 log h_odd 的作用 ===')
for t_ in sorted(set(r['t'] for r in rows)):
    for h4 in (0, 1):
        s = [r for r in rows if r['t'] == t_ and r['has4'] == h4 and r['N'] >= 512]
        if len(s) < 40:
            continue
        zz = [math.log(r['N']) for r in s]
        v = partial([r['sha'] for r in s], [math.log(r['hodd']) for r in s], zz)
        print('  t=%d has4=%d N=%-4d partial(Sha, log h_odd|log|D|)=%s  mean Sha=%.2f'
              % (t_, h4, len(s), ('%+.3f' % v) if v else '—',
                 sum(r['sha'] for r in s) / len(s)))

print()
print('=== 表 C 行 ===')
for row in tabC:
    print('|'.join(row))

# ---- F. 回归：log Sha = a + b log|D| + c log h_odd + d h2
print()
print('=== F 多元回归 log Sha ~ log N + log h_odd + h2 ===')
X = []; Y = []
for r in rows:
    X.append([1.0, math.log(r['N']), math.log(r['hodd']), float(r['h2'])])
    Y.append(math.log(r['sha']))
k = 4
A = [[sum(X[i][a] * X[i][b] for i in range(len(X))) for b in range(k)] for a in range(k)]
B = [sum(X[i][a] * Y[i] for i in range(len(X))) for a in range(k)]
for i in range(k):
    p = max(range(i, k), key=lambda j: abs(A[j][i]))
    A[i], A[p] = A[p], A[i]; B[i], B[p] = B[p], B[i]
    for j in range(i + 1, k):
        f = A[j][i] / A[i][i]
        for m in range(i, k):
            A[j][m] -= f * A[i][m]
        B[j] -= f * B[i]
coef = [0.0] * k
for i in range(k - 1, -1, -1):
    coef[i] = (B[i] - sum(A[i][j] * coef[j] for j in range(i + 1, k))) / A[i][i]
print('  截距 %.4f  log|D| %.4f  log h_odd %.4f  h2 %.4f' % tuple(coef))
pred = [sum(coef[j] * X[i][j] for j in range(k)) for i in range(len(X))]
my = sum(Y) / len(Y)
ss = sum((Y[i] - my) ** 2 for i in range(len(Y)))
sr = sum((Y[i] - pred[i]) ** 2 for i in range(len(Y)))
print('  R^2 = %.4f' % (1 - sr / ss))
print('  注：log h = log2*h2 + log h_odd，故 h2 的系数 = 每加一档 2-部带来的 exp(系数) 倍 Sha')
print('  等价：h2 系数 %.4f vs log h 系数 %.4f → 2-部每翻倍给 %.3f 倍，奇部每翻倍给 %.3f 倍'
      % (coef[3], coef[2], math.exp(coef[3]), math.exp(coef[2])))