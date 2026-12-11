# -*- coding: utf-8 -*-
"""84：t=1 的 268 行按 |Δ| mod 8 / mod 3 切分，看 P(Sha 偶) 是否只依赖小模数类"""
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
    R.append(dict(d=d, N=N, c=cc, h=h, sha=sh, tam=tam[d], t=t,
                  h2=v2(h), s2=v2(sh), ev=1 if v2(sh) > 0 else 0))

S = [r for r in R if r['t'] == 1]
print('t=1 行数:', len(S))
print('tam 分布:', dict(Counter(r['tam'] for r in S)))
print('|Δ| 范围: %d – %d' % (min(r['N'] for r in S), max(r['N'] for r in S)))
print('小特例:', sorted(r['N'] for r in S if r['N'] <= 8))
print('P(Sha 偶) = %.4f  (%d/%d)' % (sum(r['ev'] for r in S) / len(S),
                                   sum(r['ev'] for r in S), len(S)))
print()


def chi2_indep(rows3):
    """rows3: list of (label, n, k)  k = Sha 偶数个数"""
    tot = sum(n for _, n, _ in rows3)
    kk = sum(k for _, _, k in rows3)
    p = kk / tot
    chi = 0.0
    for _, n, k in rows3:
        for obs, ex in ((k, n * p), (n - k, n * (1 - p))):
            if ex > 0:
                chi += (obs - ex) ** 2 / ex
    return chi, len(rows3) - 1


def block(name, keyfun, minn=12):
    g = defaultdict(list)
    for r in S:
        g[keyfun(r)].append(r)
    rows = []
    for k in sorted(g):
        s = g[k]
        if len(s) < minn:
            continue
        rows.append((str(k), len(s), sum(r['ev'] for r in s)))
    if len(rows) < 2:
        print('  %-10s 可比的类不足（各类 < %d 行），无法检验' % (name, minn))
        return
    chi, df = chi2_indep(rows)
    pv = 1.0
    # 卡方生存函数（df 用正则化不完全伽马）
    try:
        from math import lgamma, exp
        x = chi / 2.0
        a = df / 2.0
        # 上尾
        s = 0.0
        term = 1.0 / a
        k = 0
        # 级数
        total = term
        n = 1
        while n < 500:
            term *= x / (a + n)
            total += term
            if term < 1e-18 * abs(total):
                break
            n += 1
        lower = math.exp(-x + a * math.log(x) - lgamma(a)) * total
        pv = max(0.0, 1.0 - lower)
    except Exception:
        pv = float('nan')
    print('  %-10s chi2=%6.2f df=%d p=%.4f' % (name, chi, df, pv))
    for lab, n, k in rows:
        print('      %-6s N=%-4d P(偶)=%.3f  meanSha=%6.2f  meanv2=%4.2f'
              % (lab, n, k / n,
                 sum(r['sha'] for r in S if str(keyfun(r)) == lab) / n,
                 sum(r['s2'] for r in S if str(keyfun(r)) == lab) / n))


print('=== 1. 小模数类的分布与 P(Sha 偶) ===')
block('|Δ| mod 8', lambda r: r['N'] % 8)
print()
block('|Δ| mod 3', lambda r: r['N'] % 3)
print()
block('|Δ| mod 12', lambda r: r['N'] % 12)
print()
block('|Δ| mod 24', lambda r: r['N'] % 24)

print()
print('=== 2. 二维 (mod 8) x (mod 3) ===')
g = defaultdict(list)
for r in S:
    g[(r['N'] % 8, r['N'] % 3)].append(r)
for k in sorted(g):
    s = g[k]
    if len(s) < 15:
        print('   (%d,%d) N=%-3d 样本太少' % (k[0], k[1], len(s)))
        continue
    print('   (%d,%d) N=%-3d P(偶)=%.3f  meanSha=%6.2f  mean|Δ|=%.0f'
          % (k[0], k[1], len(s), sum(r['ev'] for r in s) / len(s),
             sum(r['sha'] for r in s) / len(s), sum(r['N'] for r in s) / len(s)))

print()
print('=== 3. 关键是控制大小：t=1 内按 |Δ| 四分位 ===')
Ss = sorted(S, key=lambda r: r['N'])
q = 4
for i in range(q):
    s = Ss[i * len(Ss) // q:(i + 1) * len(Ss) // q]
    print('  Q%d  |Δ| %5d–%-5d N=%-3d P(偶)=%.3f  meanSha=%6.2f'
          % (i + 1, s[0]['N'], s[-1]['N'], len(s), sum(r['ev'] for r in s) / len(s),
             sum(r['sha'] for r in s) / len(s)))

print()
print('=== 4. 控制大小后，模数类还有没有残余：在每个四分位内部看 mod 8 与 mod 3 ===')
for i in range(q):
    s = Ss[i * len(Ss) // q:(i + 1) * len(Ss) // q]
    for keyname, keyfun in (('mod8', lambda r: r['N'] % 8), ('mod3', lambda r: r['N'] % 3)):
        gg = defaultdict(list)
        for r in s:
            gg[keyfun(r)].append(r)
        out = []
        for k in sorted(gg):
            t_ = gg[k]
            if len(t_) < 10:
                continue
            out.append('%s=%d:%.2f(%d)' % (keyname[-1], k, sum(r['ev'] for r in t_) / len(t_), len(t_)))
        if out:
            print('  Q%d  %s' % (i + 1, '  '.join(out)))

print()
print('=== 5. 探索性：其他模数（注意多重比较）===')
for m in (5, 7, 11, 13, 16, 20, 24, 28, 40):
    g2 = defaultdict(list)
    for r in S:
        g2[r['N'] % m].append(r)
    rows = [(str(k), len(v), sum(r['ev'] for r in v)) for k, v in sorted(g2.items()) if len(v) >= 15]
    if len(rows) < 2:
        continue
    chi, df = chi2_indep(rows)
    print('  mod %-2d  chi2=%5.2f df=%-2d  最高/最低 P(偶): %.2f / %.2f  (%d 类可比)'
          % (m, chi, df, max(k / n for _, n, k in rows), min(k / n for _, n, k in rows), len(rows)))

print()
print('=== 6. c 的奇偶直接看（t=1 时 tam 全 2，则 c^2=Sha）===')
same = all(r['tam'] == 2 for r in S)
print('  t=1 的 tam 是否全为 2:', same)
if same:
    print('  c 奇 ⟺ Sha 奇。c 的奇偶分布:', dict(Counter(r['c'] % 2 for r in S)))
print('  c 值分布:', dict(sorted(Counter(r['c'] for r in S).items())))

print()
print('=== 7. t=1 内 h 与 |Δ| 的关系（h 应约 √|Δ|/π · L(1,χ)）===')
def ols(xs, ys):
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
    sxx = sum((v - mx) ** 2 for v in xs)
    return None if sxx == 0 else sum((xs[i] - mx) * (ys[i] - my) for i in range(n)) / sxx


b = ols([math.log(r['N']) for r in S], [math.log(r['h']) for r in S])
print('  log h 对 log|Δ| 斜率 = %.3f' % b)
print('  Spearman(|Δ|, h) = %.3f' % 0) if False else None
res = [math.log(r['h']) - b * math.log(r['N']) for r in S]
b2 = ols([math.log(r['sha']) for r in S], res)
print('  log Sha 对 log h 残差斜率 = %.3f' % b2)