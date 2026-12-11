# -*- coding: utf-8 -*-
"""87 号统计：37a1 的 Sha 结构 + t 台阶 + 与 43a1/89a1 对照"""
import glob, math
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


def chi2_sf(x, df=1):
    if df == 1:
        return math.erfc(math.sqrt(x / 2))
    return math.exp(-x / 2)


rows = []
n0 = 0
for fn in glob.glob(B + r'\_c87_*.res'):
    for ln in open(fn, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) != 5:
            continue
        if f[1] == '0':
            n0 += 1
            continue
        a, b = f[4].split(',')
        rows.append(dict(d=int(f[0]), N=-int(f[0]), c=int(f[1]), tam=int(f[2]),
                         sha=int(f[3]) ** 2, sr=int(f[3]), rb=int(b),
                         t=tsf(-int(f[0])), k=v2(int(f[2]))))
print('37a1：总行 %d（L=0 共 %d，占 %.1f%%）' % (len(rows), n0, 100.0 * n0 / (len(rows) + n0)))
print('残差 b 最差 = %d（全部 ≤ −80 即视为干净）' % max(r['rb'] for r in rows))
bad = [r for r in rows if r['rb'] > -80]
print('Sha 非整平方行数 =', len(bad))

print('\ntam 分布:', dict(sorted(Counter(r['tam'] for r in rows).items())))
print('v2(d) × v2(tam) 交叉:')
cc = Counter((min(v2(r['N']), 3), v2(r['tam'])) for r in rows)
for k in sorted(cc):
    print('  v2(d)=%d v2(tam)=%d : %d' % (k[0], k[1], cc[k]))
print('v2(tam)=0 的行里 v2(d) 分布:', dict(sorted(Counter(min(v2(r['N']), 3) for r in rows if v2(r['tam']) == 0).items())))
print('Sha 取值分布:', dict(sorted(Counter(r['sha'] for r in rows).items())))
print('t 分布:', dict(sorted(Counter(r['t'] for r in rows).items())))


def pp(s):
    return sum(1 for r in s if r['sha'] % 2 == 1) / len(s)


def two(s):
    A = [r for r in s if r['t'] == 1]; Bb = [r for r in s if r['t'] >= 2]
    pa, pb = pp(A), pp(Bb)
    se = math.sqrt(pa * (1 - pa) / len(A) + pb * (1 - pb) / len(Bb))
    if se == 0:
        return pa, len(A), pb, len(Bb), pa - pb, float('nan'), float('nan')
    z = (pa - pb) / se
    return pa, len(A), pb, len(Bb), pa - pb, z, chi2_sf(z * z)


print('\n=== 判据：t = 1 vs t ≥ 2（P(Sha 奇)）===')
for lab, s in (('全体', rows),
               ('tam=2 层内', [r for r in rows if r['tam'] == 2]),
               ('tam=1 层内', [r for r in rows if r['tam'] == 1]),
               ('tam=4 层内', [r for r in rows if r['tam'] == 4])):
    if not [r for r in s if r['t'] == 1] or not [r for r in s if r['t'] >= 2]:
        print('  %-10s 该层缺 t=1 或 t>=2' % lab)
        continue
    a, na, b, nb, df, z, p = two(s)
    print('  %-10s t=1 %.4f (%d)  t>=2 %.4f (%d)  diff %+.4f  z=%.2f  p=%.2e'
          % (lab, a, na, b, nb, df, z, p))

print('\n按 t 的 P(Sha 奇)：')
for t in sorted(set(r['t'] for r in rows)):
    s = [r for r in rows if r['t'] == t]
    print('  t=%2d  n=%4d  P=%.3f' % (t, len(s), pp(s)))
print('按 t 的 P(Sha 奇)（仅 tam=2）：')
for t in sorted(set(r['t'] for r in rows)):
    s = [r for r in rows if r['t'] == t and r['tam'] == 2]
    if s:
        print('  t=%2d  n=%4d  P=%.3f' % (t, len(s), pp(s)))

# MH 十分位
ds = sorted(rows, key=lambda r: r['N'])
st = defaultdict(list)
for i, r in enumerate(ds):
    st[min(9, i * 10 // len(ds))].append(r)
N = D = 0.0
print('\n|Δ| 十分位（t=1 vs t≥2）:')
for s in sorted(st):
    sub = st[s]
    A = [r for r in sub if r['t'] == 1]; Bb = [r for r in sub if r['t'] >= 2]
    if len(A) < 8 or len(Bb) < 8:
        print('  S%d 跳过 (%d/%d)' % (s, len(A), len(Bb))); continue
    a1 = sum(1 for r in A if r['sha'] % 2); n1 = len(A)
    a2 = sum(1 for r in Bb if r['sha'] % 2); n2 = len(Bb)
    Nn = n1 + n2; K = a1 + a2
    e = n1 * K / Nn; v = n1 * n2 * K * (Nn - K) / (Nn * Nn * (Nn - 1))
    N += a1 - e; D += v
    print('  S%d  %d-%d  %.3f(%d) vs %.3f(%d)  diff %+.3f'
          % (s, sub[0]['N'], sub[-1]['N'], a1 / n1, n1, a2 / n2, n2, a1 / n1 - a2 / n2))
z = N / math.sqrt(D)
print('MH: OR=%.3f chi2=%.2f z=%.2f p=%.2e' % (math.exp(2 * N / D), z * z, z, chi2_sf(z * z)))

print('\n=== 三曲线并置 ===')
print('%-6s %-14s %-14s %-9s %-9s' % ('曲线', 't=1', 't>=2', 'diff', 'z'))
for lab, a, na, b, nb, df, zz, p in (
        ('37a1',) + tuple(two(rows)),
        ('43a1', 0.5604, 273, 0.7471, 1044, -0.1867, -5.67, 1.4e-8),
        ('89a1', 0.5572, 944, 0.7274, 1060, -0.1702, -8.04, 9.4e-16)):
    print('%-6s %.4f (%-5d) %.4f (%-5d) %+.4f  %.2f' % (lab, a, na, b, nb, df, zz))
print('\n=== 37a1 t × tam 交叉（P(Sha 奇) 与行数）===')
for t in sorted(set(r['t'] for r in rows)):
    line = '  t=%d ' % t
    for tm in (1, 2, 4, 8, 16):
        s = [r for r in rows if r['t'] == t and r['tam'] == tm]
        line += '| tam=%d %s ' % (tm, ('%.3f(%d)' % (pp(s), len(s))) if s else '—')
    print(line)
print('\n=== 组成分解：t=1 与 t≥2 的 tam 构成 ===')
for lab, s in (('t=1', [r for r in rows if r['t'] == 1]), ('t>=2', [r for r in rows if r['t'] >= 2])):
    tot = len(s)
    print('  %-5s n=%d : ' % (lab, tot) + '  '.join(
        'tam=%d %.0f%%' % (tm, 100.0 * len([r for r in s if r['tam'] == tm]) / tot) for tm in (1, 2, 4, 8, 16)))
print('\n=== 同层对照（37a1）===')
for tm in (1, 4):
    s = [r for r in rows if r['tam'] == tm]
    a = [r for r in s if r['t'] == 1]; b = [r for r in s if r['t'] == 2]
    if a and b:
        print('  tam=%d : t=1 %.3f(%d)  t=2 %.3f(%d)  t>=3 %.3f(%d)'
              % (tm, pp(a), len(a), pp(b), len(b), pp([r for r in s if r['t'] >= 3]), len([r for r in s if r['t'] >= 3])))
print('\ntam=2 层内：')
a, na, b, nb, df, zz, p = two([r for r in rows if r['tam'] == 2])
print('  37a1(tam=2) 无 t=1 行，t=2 起 %.3f(%d)' % (pp([r for r in rows if r['tam'] == 2 and r['t'] == 2]),
                                                len([r for r in rows if r['tam'] == 2 and r['t'] == 2])))
print('  43a1 0.559 (272) vs 0.765 (592)  -0.206  z=-5.93')
print('  89a1 0.557 (944) vs 0.770 (661)  -0.213  z=-9.25')

# mod 8（仅 t=1，Δ 奇）
print('\nmod 8（t=1 且 Δ 奇）：')
for lab, m in ((3, 3), (7, 7)):
    s = [r for r in rows if r['t'] == 1 and r['N'] % 8 == m]
    print('  N≡%d mod 8: n=%d P=%.3f' % (m, len(s), pp(s) if s else float('nan')))
a = [r for r in rows if r['t'] == 1 and r['N'] % 8 == 3]
b = [r for r in rows if r['t'] == 1 and r['N'] % 8 == 7]
if a and b:
    pa, pb = pp(a), pp(b)
    se = math.sqrt(pa * (1 - pa) / len(a) + pb * (1 - pb) / len(b))
    z = (pa - pb) / se
    print('  差 %+.3f z=%.2f p=%.4f' % (pa - pb, z, chi2_sf(z * z)))