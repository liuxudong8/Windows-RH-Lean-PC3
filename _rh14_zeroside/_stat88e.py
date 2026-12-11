# -*- coding: utf-8 -*-
"""88e：按格子的 v2(#Sha) 分布 + 例外格 (v2=0,tam=2) 的 t 细分"""
import math
from collections import Counter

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


def load(fn):
    rows = []
    for ln in open(fn, encoding='utf-8'):
        f = ln.strip().split('|')
        if len(f) != 5 or f[1] == '0':
            continue
        d = int(f[0])
        rows.append(dict(N=-d, tam=int(f[2]), sha=int(f[3]) ** 2, t=tsf(-d), e=min(v2(-d), 4)))
    return rows


for tag, name in (('37', '37a1'), ('43', '43a1'), ('89', '89a1')):
    fn = B + (r'\_c88_all.res' if tag == '37' else r'\_c88%s_all.res' % tag)
    rows = load(fn)
    print('\n##### %s  n=%d' % (name, len(rows)))
    print('  格子 → v2(#Sha) 分布:')
    for e in sorted(set(r['e'] for r in rows)):
        for tm in sorted(set(r['tam'] for r in rows if r['e'] == e)):
            cell = [r for r in rows if r['e'] == e and r['tam'] == tm]
            dist = Counter(v2(r['sha']) for r in cell)
            mx = max(dist)
            print('    v2=%d tam=%2d n=%4d  v2(Sha): %s%s' % (
                e, tm, len(cell), dict(sorted(dist.items())),
                '   <<< 全为 0' if mx == 0 else ''))
    # 例外格
    for e in (0,):
        cell = [r for r in rows if r['e'] == e and r['tam'] == 2]
        if not cell:
            continue
        print('  例外格 v2=0,tam=2 按 t:')
        for t in sorted(set(r['t'] for r in cell)):
            s = [r for r in cell if r['t'] == t]
            p = sum(1 for r in s if r['sha'] % 2) / len(s)
            print('    t=%d n=%3d P=%.3f' % (t, len(s), p))