# -*- coding: utf-8 -*-
"""88f：格子内再按 Δ 的奇部 mod 8 切，看确定性来自哪里"""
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
        N = -d
        rows.append(dict(N=N, tam=int(f[2]), sha=int(f[3]) ** 2, t=tsf(N),
                         e=min(v2(N), 4), u=(N >> min(v2(N), 4)) % 8))
    return rows


for tag, name in (('37', '37a1'), ('43', '43a1'), ('89', '89a1')):
    fn = B + (r'\_c88_all.res' if tag == '37' else r'\_c88%s_all.res' % tag)
    rows = load(fn)
    print('\n##### %s' % name)
    for e in sorted(set(r['e'] for r in rows)):
        for tm in sorted(set(r['tam'] for r in rows if r['e'] == e)):
            cell = [r for r in rows if r['e'] == e and r['tam'] == tm]
            if len(cell) < 40:
                continue
            line = '  v2=%d tam=%2d n=%4d | ' % (e, tm, len(cell))
            for u in sorted(set(r['u'] for r in cell)):
                s = [r for r in cell if r['u'] == u]
                p = sum(1 for r in s if r['sha'] % 2) / len(s)
                line += 'u%%8=%d %.3f(%d)  ' % (u, p, len(s))
            print(line)