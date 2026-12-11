# -*- coding: utf-8 -*-
"""88 号统计：37a1 推到 4e4 后的结构复检"""
import math
from collections import Counter, defaultdict

B = r'C:\proj2\_rh14_zeroside'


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


def chi2_sf(x):
    return math.erfc(math.sqrt(x / 2))


rows = []
n0 = 0
for ln in open(B + r'\_c88_all.res', encoding='utf-8'):
    f = ln.strip().split('|')
    if len(f) != 5:
        continue
    d = int(f[0])
    if f[1] == '0':
        n0 += 1
        continue
    rb = int(f[4].split(',')[1])
    rows.append(dict(d=d, N=-d, c=int(f[1]), tam=int(f[2]), cs=int(f[3]),
                     sha=int(f[3]) ** 2, rb=rb, t=tsf(-d), k=v2(int(f[2]))))

tot = len(rows) + n0
print('=== 1 数据口径 ===')
print('行 %d（L=0 %d，占 %.2f%%）  |Δ| ≤ %d' % (tot, n0, 100.0 * n0 / tot, max(r['N'] for r in rows)))
print('Sha 残差最差 %d；非整平方 %d 行' % (max(r['rb'] for r in rows),
                                     sum(1 for r in rows if r['rb'] > -80)))
print('tam 分布:', dict(sorted(Counter(r['tam'] for r in rows).items())))
print('t 分布:', dict(sorted(Counter(r['t'] for r in rows).items())))
print('v2(Δ)=0 行数 %d；v2=2 %d；v2=3 %d；v2≥4 %d' % tuple(
    sum(1 for r in rows if min(v2(r['N']), 4) == k) for k in (0, 2, 3, 4)))


def pp(s):
    return sum(1 for r in s if r['sha'] % 2 == 1) / len(s)


def two(s):
    A = [r for r in s if r['t'] == 1]
    Bb = [r for r in s if r['t'] >= 2]
    pa, pb = pp(A), pp(Bb)
    se = math.sqrt(pa * (1 - pa) / len(A) + pb * (1 - pb) / len(Bb))
    z = (pa - pb) / se
    return pa, len(A), pb, len(Bb), pa - pb, z, chi2_sf(z * z)


def ci(s):
    p = pp(s); n = len(s); se = math.sqrt(p * (1 - p) / n)
    return '%.4f ± %.4f (%d)' % (p, 1.96 * se, n)


print('\n=== 2 主判据：t = 1 vs t ≥ 2（P(Sha 奇)）===')
print('  t=1  %s' % ci([r for r in rows if r['t'] == 1]))
print('  t>=2 %s' % ci([r for r in rows if r['t'] >= 2]))
A1, NA1, B1, NB1, DF1, Z1, P1 = two(rows)
print('  差 %+.4f  z=%.2f  p=%.2e' % (DF1, Z1, P1))
print('  87 号（|Δ|≤1e4）: 0.9247(279) vs 0.7630(1038)  +0.1617  z=+7.86')

# MH 十分位
ds = sorted(rows, key=lambda r: r['N'])
st = defaultdict(list)
for i, r in enumerate(ds):
    st[min(9, i * 10 // len(ds))].append(r)
NN = DD = 0.0
print('\n  |Δ| 十分位：')
for s in sorted(st):
    sub = st[s]
    A = [r for r in sub if r['t'] == 1]; Bb = [r for r in sub if r['t'] >= 2]
    if len(A) < 8 or len(Bb) < 8:
        continue
    a1 = sum(1 for r in A if r['sha'] % 2); n1 = len(A)
    a2 = sum(1 for r in Bb if r['sha'] % 2); n2 = len(Bb)
    Nn = n1 + n2; K = a1 + a2
    e = n1 * K / Nn; v = n1 * n2 * K * (Nn - K) / (Nn * Nn * (Nn - 1))
    NN += a1 - e; DD += v
    print('    S%d %5d-%5d  %.3f(%d) vs %.3f(%d)  %+.3f' % (
        s, sub[0]['N'], sub[-1]['N'], a1 / n1, n1, a2 / n2, n2, a1 / n1 - a2 / n2))
zz = NN / math.sqrt(DD)
print('  MH: OR=%.3f chi2=%.2f z=%.2f p=%.2e' % (math.exp(2 * NN / DD), zz * zz, zz, chi2_sf(zz * zz)))

print('\n=== 3 组成：t × tam（P(Sha 奇) / 行数）===')
for t in sorted(set(r['t'] for r in rows)):
    line = '  t=%d n=%4d ' % (t, sum(1 for r in rows if r['t'] == t))
    for tm in (1, 2, 4, 8, 16):
        s = [r for r in rows if r['t'] == t and r['tam'] == tm]
        line += '| %d: %s ' % (tm, ('%.3f(%d)' % (pp(s), len(s))) if s else '—')
    print(line)
print('  t=1 的 tam 构成: ' + '  '.join(
    'tam=%d %.0f%%' % (tm, 100.0 * sum(1 for r in rows if r['t'] == 1 and r['tam'] == tm) /
                       sum(1 for r in rows if r['t'] == 1)) for tm in (1, 2, 4, 8, 16)))
print('  t>=2 的 tam 构成: ' + '  '.join(
    'tam=%d %.0f%%' % (tm, 100.0 * sum(1 for r in rows if r['t'] >= 2 and r['tam'] == tm) /
                       sum(1 for r in rows if r['t'] >= 2)) for tm in (1, 2, 4, 8, 16)))

print('\n=== 4 硬核：v2(Δ)=0 层（Δ 奇、2 不分歧）按 t 拆分 ===')
for t in (1, 2, 3, 4):
    s = [r for r in rows if v2(r['N']) == 0 and r['t'] == t]
    if s:
        print('  t=%d  %s' % (t, ci(s)))

print('\n=== 5 tam=1 ⇒ Sha 奇 ===')
s = [r for r in rows if r['tam'] == 1]
print('  tam=1: %d 行，其中 Sha 奇 %d 行，比例 %.4f' % (
    len(s), sum(1 for r in s if r['sha'] % 2), pp(s)))
print('  按 v2(Δ):', {k: (sum(1 for r in s if v2(r['N']) == k), sum(1 for r in s if v2(r['N']) == k and r['sha'] % 2)) for k in sorted(set(v2(r['N']) for r in s))})
print('  87 号: 37a1 517/517（跨 v2=0,2）')

print('\n=== 6 mod 8（t=1，Δ 奇）===')
a = [r for r in rows if r['t'] == 1 and r['N'] % 8 == 3]
b = [r for r in rows if r['t'] == 1 and r['N'] % 8 == 7]
for lab, s in (('≡3', a), ('≡7', b)):
    print('  N%s mod 8: %s' % (lab, ci(s) if s else '—'))
if a and b:
    pa, pb = pp(a), pp(b)
    se = math.sqrt(pa * (1 - pa) / len(a) + pb * (1 - pb) / len(b))
    print('  差 %+.3f z=%.2f p=%.4f' % (pa - pb, (pa - pb) / se, chi2_sf((pa - pb) ** 2 / se ** 2)))
print('  87 号: 无（1e4 内 t=1 只有 279 行，mod 8 只作候选）')

print('\n=== 7 稳定性：同一量在 1e4 与 4e4 上 ===')
sub = [r for r in rows if r['N'] <= 10000]
if sub:
    q1, qn1, q2, qn2, qd, qz, qp = two(sub)
    print('  |Δ|≤1e4 : t=1 %.4f(%d) vs %.4f(%d) %+.4f z=%.2f' % (q1, qn1, q2, qn2, qd, qz))
    print('  |Δ|≤4e4 : t=1 %.4f(%d) vs %.4f(%d) %+.4f z=%.2f' % (A1, NA1, B1, NB1, DF1, Z1))