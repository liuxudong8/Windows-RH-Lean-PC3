# -*- coding: utf-8 -*-
"""88b：t 的效应是不是 tam=1 那格的投影？三曲线分层检验"""
import glob, math
from collections import Counter, defaultdict

B = r'C:\proj2\_rh14_zeroside'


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


def pp(s):
    return sum(1 for r in s if r['sha'] % 2 == 1) / len(s)


def ci(s):
    p = pp(s); n = len(s)
    return '%.4f±%.4f(%d)' % (p, 1.96 * math.sqrt(p * (1 - p) / n), n)


def chi2_sf(x):
    return math.erfc(math.sqrt(x / 2))


# ---------- 37a1 (4e4) ----------
rows = []
for ln in open(B + r'\_c88_all.res', encoding='utf-8'):
    f = ln.strip().split('|')
    if len(f) != 5 or f[1] == '0':
        continue
    d = int(f[0])
    rows.append(dict(d=d, N=-d, tam=int(f[2]), sha=int(f[3]) ** 2, t=tsf(-d)))

print('=== A  37a1 的两格模型：P(Sha 奇) = 1·[tam=1] + r·[tam>1] ===')
s1 = [r for r in rows if r['tam'] == 1]
s2 = [r for r in rows if r['tam'] > 1]
print('  tam=1 : %s' % ci(s1))
print('  tam>1 : %s' % ci(s2))
r0 = pp(s2)
print('  tam>1 按 tam 细分:')
for tm in sorted(set(r['tam'] for r in s2)):
    print('    tam=%2d  %s' % (tm, ci([r for r in s2 if r['tam'] == tm])))
print('  tam>1 按 t 细分:')
for t in sorted(set(r['t'] for r in s2)):
    print('    t=%d  %s' % (t, ci([r for r in s2 if r['t'] == t])))

print('\n  逐 t：观测 vs 模型预测（p_pred = f1 + (1-f1)·%.4f）' % r0)
print('  %-4s %-6s %-7s %-20s %-20s %s' % ('t', 'n', 'f1', '观测', '预测', '差'))
for t in sorted(set(r['t'] for r in rows)):
    s = [r for r in rows if r['t'] == t]
    f1 = len([r for r in s if r['tam'] == 1]) / len(s)
    pred = f1 + (1 - f1) * r0
    obs = pp(s)
    print('  %-4d %-6d %-7.3f %.4f(%d)%s %-20.4f %+.4f'
          % (t, len(s), f1, obs, len(s), ' ' * 6, pred, obs - pred))

# CMH：按 tam 分 5 层（tam=1,2,4,8,16），比较 t=1 vs t>=2
print('\n  CMH（分层变量 = tam，t=1 vs t>=2）：')
num = den = 0.0
for tm in sorted(set(r['tam'] for r in rows)):
    A = [r for r in rows if r['tam'] == tm and r['t'] == 1]
    Bb = [r for r in rows if r['tam'] == tm and r['t'] >= 2]
    if not A or not Bb:
        print('    tam=%2d  t=1 %d / t>=2 %d  —— 该层不成对，无法对照' % (tm, len(A), len(Bb)))
        continue
    a1 = sum(1 for r in A if r['sha'] % 2); n1 = len(A)
    a2 = sum(1 for r in Bb if r['sha'] % 2); n2 = len(Bb)
    Nn = n1 + n2; K = a1 + a2
    e = n1 * K / Nn; v = n1 * n2 * K * (Nn - K) / (Nn * Nn * (Nn - 1))
    num += a1 - e; den += v
    print('    tam=%2d  %.3f(%d) vs %.3f(%d)  差 %+.3f' % (tm, a1 / n1, n1, a2 / n2, n2, a1 / n1 - a2 / n2))
z = num / math.sqrt(den)
print('  CMH 合计 z=%.2f  p=%.2e  （边际 z 是 15.17）' % (z, chi2_sf(z * z)))

# ---------- 43a1 对照 ----------
print('\n=== B  43a1：同样两格模型（tam 来自 _tam86.res）===')
tam43 = {}
for ln in open(B + r'\_tam86.res', encoding='utf-8', errors='ignore'):
    p = ln.strip().split('|')
    if len(p) == 2 and p[0].lstrip('-').isdigit():
        tam43[int(p[0])] = int(p[1])
r43 = []
for fn in glob.glob(B + r'\_c86_*.res'):
    for ln in open(fn, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) != 4 or f[1] == '0':
            continue
        d = int(f[0])
        if d not in tam43:
            continue
        r43.append(dict(d=d, N=-d, tam=tam43[d], cs=int(f[2]), sha=int(f[2]) ** 2, t=tsf(-d)))
print('  行 %d' % len(r43))
s1 = [r for r in r43 if r['tam'] == 1]
s2 = [r for r in r43 if r['tam'] > 1]
print('  tam=1 : %s' % ci(s1))
print('  tam>1 : %s' % ci(s2))
f1 = len([r for r in r43 if r['tam'] == 1]) / len(r43)
pred = f1 + (1 - f1) * pp(s2)
print('  全体：观测 %.4f  预测 %.4f' % (pp(r43), pred))
print('  t=1 %s   t>=2 %s' % (ci([r for r in r43 if r['t'] == 1]), ci([r for r in r43 if r['t'] >= 2])))
print('  t=1 里 tam=1 占比 %.3f' % (len([r for r in r43 if r['t'] == 1 and r['tam'] == 1]) /
                                 max(1, len([r for r in r43 if r['t'] == 1]))))
print('  t>=2 里 tam=1 占比 %.3f' % (len([r for r in r43 if r['t'] >= 2 and r['tam'] == 1]) /
                                  max(1, len([r for r in r43 if r['t'] >= 2]))))
print('  t=1 的 tam 构成:', dict(sorted(Counter(r['tam'] for r in r43 if r['t'] == 1).items())))
print('  t>=2 的 tam 构成:', dict(sorted(Counter(r['tam'] for r in r43 if r['t'] >= 2).items())))