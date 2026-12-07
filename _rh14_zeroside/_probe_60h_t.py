# -*- coding: utf-8 -*-
"""60h: 固定 Gauss-Legendre 节点，快速算 H_t(z)，扫 t 看 Hankel 正定性。

H_t(z) = 4 * sum_i w_i e^{t u_i^2} Phi(u_i) cos(z u_i),  u_i in [0,2.5]
"""
import json
import os
import time
import numpy as np
import mpmath as mp

mp.mp.dps = 40
BASE = r'C:\proj2\_rh14_zeroside'
pi = mp.pi
Y1 = mp.mpf('0.005005244123594116078809401')
NG = 400


def Phi(u):
    s = mp.mpf(0)
    for n in range(1, 31):
        s += (2 * pi ** 2 * n ** 4 * mp.e ** (mp.mpf(9) / 2 * u)
              - 3 * pi * n ** 2 * mp.e ** (mp.mpf(5) / 2 * u)) \
             * mp.e ** (-pi * n ** 2 * mp.e ** (2 * u))
    return s


x, w = np.polynomial.legendre.leggauss(NG)
U = [mp.mpf(1.25) * (mp.mpf(str(xi)) + 1) for xi in x]
W = [mp.mpf(1.25) * mp.mpf(str(wi)) for wi in w]
print('precomputing Phi on %d nodes ...' % NG)
PHI = [Phi(ui) for ui in U]
print('done.')

print('Xi(0) approx =', mp.nstr(4 * sum(W[i] * PHI[i] for i in range(NG)), 15))


def Ht(z, t, tpow=None):
    s = mp.mpf(0)
    for i in range(NG):
        e = tpow[i] if tpow is not None else mp.e ** (t * U[i] ** 2)
        s += W[i] * e * PHI[i] * mp.cos(z * U[i])
    return 4 * s


R = mp.mpf(12)
M = 160
NJ = 12
NH = 5
TH = [2 * pi * k / M for k in range(M)]
Z = [R * mp.e ** (1j * a) for a in TH]


def contour(t):
    tpow = [mp.e ** (t * U[i] ** 2) for i in range(NG)]
    vv = [Ht(z, t, tpow) for z in Z]
    re = np.array([float(mp.re(mp.log(v))) for v in vv])
    im = np.unwrap(np.array([float(mp.im(mp.log(v))) for v in vv]))
    ps = []
    for j in range(1, NJ + 1):
        acc = 0j
        for k in range(M):
            ph = -2 * (2 * np.pi) * j * k / M
            acc += (re[k] + 1j * im[k]) * complex(np.cos(ph), np.sin(ph))
        c = acc / M
        ps.append(-mp.mpf(j) * (R ** (-2 * j)) * mp.mpc(c.real, c.imag))
    return ps


def hankel_piv(m, n):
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
                    return val, None
                L[i][i] = mp.sqrt(val)
            else:
                L[i][j] = val / L[j][j]
    return min(piv), max(piv)


print('\n   t      p_1(t)                min_piv         max_piv        verdict   sec')
rows = []
for tv in [-8.0, -4.0, -2.0, -1.0, -0.5, -0.2, -0.10, -0.05, -0.02, 0.0, 0.2]:
    t0 = time.time()
    t = mp.mpf(str(tv))
    ps = contour(t)
    m = [mp.mpf(mp.re(ps[j] / (ps[0] * Y1 ** j))) for j in range(0, 2 * NH - 1)]
    mn, mx = hankel_piv(m, NH)
    if mx is None:
        print('%5.2f  %20s  %15.5e   ---            NOT PD    %.0f'
              % (tv, mp.nstr(mp.re(ps[0]), 10), float(mn), time.time() - t0))
        rows.append(dict(t=tv, p1=float(mp.re(ps[0])), min=float(mn), max=None))
    else:
        print('%5.2f  %20s  %15.5e  %15.5e  PD        %.0f'
              % (tv, mp.nstr(mp.re(ps[0]), 10), float(mn), float(mx), time.time() - t0))
        rows.append(dict(t=tv, p1=float(mp.re(ps[0])), min=float(mn), max=float(mx)))

json.dump(rows, open(os.path.join(BASE, '_probe_60h_t.json'), 'w'), indent=1)
print('\nsaved _probe_60h_t.json')