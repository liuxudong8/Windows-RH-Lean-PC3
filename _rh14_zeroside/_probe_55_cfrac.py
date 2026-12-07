# -*- coding: utf-8 -*-
"""55: Stieltjes 连分式系数 + Nevanlinna 检验"""
import json
import mpmath as mp
import numpy as np

mp.mp.dps = 80
OUT = r'C:\proj2\_rh14_zeroside'

p = [mp.mpf(s) for s in [
    '2.3104993115419e-2', '3.717259928527e-5', '1.4417393140097e-7',
    '6.6303168025299e-10', '3.2136641506166e-12', '1.587693451491e-14',
    '7.9033257240467e-17', '3.9464713999988e-19']]   # p_1 .. p_8

# tilde measure: q_j = p_{j+1}, j = 0..7 ; q_0 = sum y_k < inf
q = p

print('q_j (j=0..7) and successive ratios q_j/q_{j-1}:')
for j in range(8):
    r = (q[j] / q[j - 1]) if j > 0 else mp.mpf(0)
    print('  j=%d  q=%.6e  ratio=%.6f' % (j, float(q[j]), float(r)))
print('  y_1 = 1/gamma_1^2 =', float(1 / mp.mpf('14.1347251417') ** 2))

# Hankel determinants D_n = det(q_{i+j}), i,j = 0..n-1
print('\nHankel determinants and ratios:')
D = []
for n in range(1, 8):
    M = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            M[i, j] = q[i + j]
    D.append(mp.det(M))
    sig = 1 if D[-1] > 0 else (-1 if D[-1] < 0 else 0)
    print('  D_%d = %.6e   sign %+d' % (n, float(D[-1]), sig))

print('\nb_n = D_{n-1} D_{n+1} / D_n^2  (n = 1..6):')
for n in range(1, 7):
    b = D[n - 1] * D[n + 1] / (D[n] ** 2)
    print('  b_%d = %.8e' % (n, float(b)))

print('\nD_n^(1/n^2) style growth check:')
for n in range(1, 8):
    print('  D_%d^(1/%d) = %.6e' % (n, n * n, float(abs(D[n - 1]) ** (mp.mpf(1) / (n * n)))))

# Nevanlinna: F(z) = sum 1/(y_k - z), Im F > 0 for Im z > 0
GAM = json.load(open(OUT + r'\_probe_47_gammas.json'))
gams = np.array([float(x) for x in GAM])
y = 1.0 / gams ** 2

print('\nNevanlinna check  F(z) = sum_k 1/(y_k - z):')
for zs in ['-0.05+0.02j', '0.002+0.001j', '-0.2+0.1j', '0.01+0.005j']:
    z = complex(zs)
    F = np.sum(1.0 / (y - z))
    print('  z=%s   F=%.6e%+.6ej   Im F=%.6e  (must be > 0)'
          % (zs, F.real, F.imag, F.imag))

# compare with Xi'/Xi route at a real point
print('\nF on real axis should have poles at z = y_k = 1/gamma_k^2:')
print('  first poles:', [float(v) for v in y[:5]])
print('  b_n above should tend to y_1 as n grows (Poincare).')