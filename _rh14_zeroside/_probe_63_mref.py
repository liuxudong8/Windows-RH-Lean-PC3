# -*- coding: utf-8 -*-
"""63: 参照解。不用围道，直接用 500 个已知零点算 p_j = sum gamma^(-2j)，
构造 m_j = p_{j+1}/(p_1 y1^j)，看 Hankel 的形状与最小主元。
这是"零点全实"时应有的答案，用来给围道结果做标尺。
"""
import json
import os
import mpmath as mp

mp.mp.dps = 60
BASE = r'C:\proj2\_rh14_zeroside'

raw = json.load(open(os.path.join(BASE, '_probe_47_gammas.json')))
gam = []
for x in raw:
    if isinstance(x, (str, float, int)):
        gam.append(mp.mpf(str(x)))
    elif isinstance(x, dict):
        for k in ('g', 'gamma', 'val', 'v'):
            if k in x:
                gam.append(mp.mpf(str(x[k])))
                break
gam = sorted([g for g in gam if g > 0])
print('n_gammas =', len(gam), '  g1 =', mp.nstr(gam[0], 20),
      '  gmax =', mp.nstr(gam[-1], 12))

g1 = gam[0]
y1 = 1 / g1 ** 2
NH = 8
NJ = 2 * NH - 1


def piv_of(m, n):
    A = [[m[i + j] for j in range(n)] for i in range(n)]
    L = [[mp.mpf(0)] * n for _ in range(n)]
    piv = []
    for i in range(n):
        for j in range(i + 1):
            val = A[i][j]
            for k in range(j):
                val -= L[i][k] * L[j][k]
            if i == j:
                piv.append(val)
                if val <= 0:
                    return val, None, piv
                L[i][i] = mp.sqrt(val)
            else:
                L[i][j] = val / L[j][j]
    return min(piv), max(piv), piv


for nterm in (13, 50, 200, 500):
    gs = gam[:nterm]
    p = []
    for j in range(1, NJ + 2):
        s = mp.mpf(0)
        for g in gs:
            s += g ** (-2 * j)
        p.append(s)
    m = [p[j] / (p[0] * y1 ** j) for j in range(0, NJ)]
    mn, mx, piv = piv_of(m, NH)
    print('\nnterm=%3d  m_j = %s' % (nterm,
          ' '.join('%.6f' % float(v) for v in m[:8])))
    print('            min_piv = %.4e   %s' % (float(mn),
          'PD' if mx is not None else 'NOT PD'))
    if mx is None:
        print('     piv = ' + ' '.join('%.2e' % float(v) for v in piv))

# 条件数与 m 的衰减率
gs = gam
p = [sum(g ** (-2 * j) for g in gs) for j in range(1, NJ + 2)]
m = [p[j] / (p[0] * y1 ** j) for j in range(0, NJ)]
print('\nfull m_j (j=0..%d):' % (NJ - 1))
for j, v in enumerate(m):
    print('  m_%2d = %.10e' % (j, float(v)))