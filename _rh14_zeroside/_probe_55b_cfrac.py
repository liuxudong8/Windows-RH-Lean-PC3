# -*- coding: utf-8 -*-
"""55b: 12 个矩的连分式系数"""
import json
import mpmath as mp
import numpy as np

mp.mp.dps = 80
OUT = r'C:\proj2\_rh14_zeroside'

d = json.load(open(OUT + r'\_probe_52.json'))
p = [mp.mpf(repr(float(x))) for x in d['p']]     # p_1 .. p_12
print('moments loaded:', len(p))
for j in range(len(p)):
    print('  p_%d = %.6e' % (j + 1, float(p[j])))

q = p          # q_j = p_{j+1}  -> tilde measure on y_k
m = len(q)

print('\nHankel determinants D_n = det(q_{i+j}), i,j = 0..n-1')
D = []
for n in range(1, (m + 2) // 2):
    M = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            M[i, j] = q[i + j]
    D.append(mp.det(M))
    print('  D_%d = %.6e  (sign %s)' % (n, float(D[-1]), '+' if D[-1] > 0 else '-'))

print('\nb_n = D_{n-1} D_{n+1} / D_n^2,  D_0 := 1')
Dfull = [mp.mpf(1)] + D
for n in range(1, len(D)):
    b = Dfull[n - 1] * Dfull[n + 1] / (Dfull[n] ** 2)
    print('  b_%d = %.8e    b_n * n^2 = %.4e' % (n, float(b), float(b * n * n)))

print('\ny_1 = 1/gamma_1^2 =', float(1 / mp.mpf('14.1347251417') ** 2))
print('y_500 = 1/gamma_500^2 =', float(1 / mp.mpf('811.1843588') ** 2))

# Nevanlinna
GAM = json.load(open(OUT + r'\_probe_47_gammas.json'))
gams = np.array([float(x) for x in GAM]); y = 1.0 / gams ** 2
print('\nNevanlinna: Im F(z) > 0 required')
for zs in ['-0.05+0.02j', '0.002+0.001j', '-0.2+0.1j', '0.01+0.005j']:
    z = complex(zs); F = np.sum(1.0 / (y - z))
    print('  z=%-14s F=%.5e%+.5ej  ImF=%.5e' % (zs, F.real, F.imag, F.imag))