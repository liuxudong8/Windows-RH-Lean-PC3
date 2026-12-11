# -*- coding: utf-8 -*-
"""89 号统计：eps2 能解释确定性格子吗"""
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


def pp(s):
    return sum(1 for r in s if r['sha'] % 2) / len(s) if s else float('nan')


def ci(s):
    p = pp(s); n = len(s)
    return '%.4f±%.4f(%d)' % (p, 1.96 * math.sqrt(p * (1 - p) / n), n)


def load(tag, shafile):
    sh = {}
    n0 = 0
    for ln in open(shafile, encoding='utf-8'):
        f = ln.strip().split('|')
        if len(f) != 5:
            continue
        if f[1] == '0':
            n0 += 1
            continue
        sh[int(f[0])] = (int(f[2]), int(f[3]) ** 2)
    rows = []
    for fn in glob.glob(B + r'\_c89%s_*.res' % tag):
        for ln in open(fn, encoding='utf-8', errors='ignore'):
            f = ln.strip().split('|')
            if len(f) != 6 or f[0].startswith('#'):
                continue
            d = int(f[0])
            if d not in sh:
                continue
            det = [x for x in f[5].split(',') if x]
            eps = {}
            cps = {}
            for it in det:
                q = it.split(':')
                p = int(q[0]); eps[p] = int(q[1]); cps[p] = int(q[2])
            N = -d
            rows.append(dict(d=d, N=N, sha=sh[d][1], tam=sh[d][0], e2=int(f[1]),
                             ty=int(f[2]), c2=int(f[3]), nm=int(f[4]),
                             eps=eps, cps=cps, w=dop(N),
                             e=min(v2(N), 4), u=(N >> min(v2(N), 4)) % 8, t=tsf(N)))
    return rows, n0


CURVES = [('37', '37a1', B + r'\_c88_all.res'),
          ('43', '43a1', B + r'\_c8843_all.res'),
          ('89', '89a1', B + r'\_c8889_all.res')]

DATA = {}
for tag, name, sf in CURVES:
    rows, n0 = load(tag, sf)
    DATA[tag] = rows
    print('%s  n=%d  (L=0 %d)  eps2 取值 %s' % (name, len(rows), n0,
                                                dict(sorted(Counter(r['e2'] for r in rows).items()))))

print('\n===== A  eps2 是不是只依赖 (v2(Δ), u mod 8) =====')
for tag, name, _ in CURVES:
    rows = DATA[tag]
    bad = 0
    tab = defaultdict(set)
    for r in rows:
        key = (r['e'], r['u'])
        tab[key].add((r['e2'], r['ty'], r['c2']))
        if len(tab[key]) > 1:
            bad += 1
    print('  %s: %d 个局部类，全部单值 = %s' % (name, len(tab), not bad))
    for key in sorted(tab):
        s = tab[key]
        print('    v2=%d u%%8=%d -> %s' % (key[0], key[1], ' / '.join(str(x) for x in sorted(s))))

print('\n===== B  P(Sha 奇) 按 eps2 =====')
for tag, name, _ in CURVES:
    rows = DATA[tag]
    for e2 in (1, -1):
        s = [r for r in rows if r['e2'] == e2]
        print('  %s eps2=%+d : %s' % (name, e2, ci(s)))

print('\n===== C  五个确定性格子 + (3,2)：eps2 / type / c2 构成 =====')
cells = [('37a1', '37', 0, 1), ('37a1', '37', 2, 1), ('43a1', '43', 3, 1),
         ('89a1', '89', 2, 2), ('89a1', '89', 3, 2),
         ('37a1', '37', 3, 2), ('43a1', '43', 0, 2), ('89a1', '89', 0, 2)]
for name, tag, e, tm in cells:
    cell = [r for r in DATA[tag] if r['e'] == e and r['tam'] == tm]
    print('  %s (%d,%d) n=%4d P=%.3f | eps2 %s | type2 %s | c2 %s' % (
        name, e, tm, len(cell), pp(cell),
        dict(sorted(Counter(r['e2'] for r in cell).items())),
        dict(sorted(Counter(r['ty'] for r in cell).items())),
        dict(sorted(Counter(r['c2'] for r in cell).items()))))

print('\n===== D  (3,2) 矛盾：epss 与奇数素因子 =====')
for name, tag in (('37a1', '37'), ('89a1', '89')):
    cell = [r for r in DATA[tag] if r['e'] == 3 and r['tam'] == 2]
    print('  %s (3,2) n=%d  P=%.4f' % (name, len(cell), pp(cell)))
    print('    u mod 8:', dict(sorted(Counter(r['u'] for r in cell).items())))
    print('    omega(Δ):', dict(sorted(Counter(r['w'] for r in cell).items())))
    print('    nminus (p|Δ 中 eps_p=-1 的个数):', dict(sorted(Counter(r['nm'] for r in cell).items())))
    print('    c_p>1 的素数个数:', dict(sorted(Counter(sum(1 for q in r['cps'].values() if q > 1) for r in cell).items())))
    print('    c2:', dict(sorted(Counter(r['c2'] for r in cell).items())))
    print('    奇数部因子的 eps_p 组合（抽样）:',
          dict(sorted(Counter(','.join('%d:%d' % (q, r['eps'][q]) for q in sorted(r['eps'])) for r in cell[:5]).items())))

print('\n===== E  全域恒等式：eps_inf(-1) * eps2 * eps_N * prod eps_p 应恒为 +1 =====')
for tag, name, _ in CURVES:
    rows = DATA[tag]
    NC = int(tag)
    cnt = Counter()
    for r in rows:
        prod = -1 * r['e2']
        for q, ep in r['eps'].items():
            prod *= ep
        if NC not in r['eps']:
            pass
        cnt[prod] += 1
    print('  %s: 乘积分布 %s（未计 p=导子 的贡献）' % (name, dict(cnt)))

print('\n===== F  nminus 的奇偶与 eps2 的关系 =====')
for tag, name, _ in CURVES:
    rows = DATA[tag]
    tab = Counter((r['e2'], r['nm'] % 2) for r in rows)
    print('  %s: (eps2, nminus mod 2) -> %s' % (name, dict(sorted(tab.items()))))
    for k in sorted(set(r['nm'] % 2 for r in rows)):
        s = [r for r in rows if r['nm'] % 2 == k]
        print('     nminus 偶' if k == 0 else '     nminus 奇', ci(s))