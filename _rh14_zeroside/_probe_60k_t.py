# -*- coding: utf-8 -*-
"""60k: N=8 但精度提到 35+ 位。GL 800 点(mp 精化), M=2048, 8 个 t。

目的：看判据加强后边界是否从 -3.10 上移（若 Lambda=0.22, 则 t*=0.88）。
"""
import json
import os
import time
import numpy as np
import mpmath as mp

mp.mp.dps = 80
BASE = r'C:\proj2\_rh14_zeroside'
pi = mp.pi
Y1 = mp.mpf('0.005005244123594116078809401')
NG = 800
R = mp.mpf(12)
M = 2048
NJ = 20
NH = 8


def Phi(u):
    s = mp.mpf(0)
    for n in range(1, 31):
        s += (2 * pi ** 2 * n ** 4 * mp.e ** (mp.mpf(9) / 2 * u)
              - 3 * pi * n ** 2 * mp.e ** (mp.mpf(5) / 2 * u)) \
             * mp.e ** (-pi * n ** 2 * mp.e ** (2 * u))
    return s


t0 = time.time()
print('building %d-point GL nodes ...' % NG, flush=True)
x_np, _ = np.polynomial.legendre.leggauss(NG)
XS, WS = [], []
for xi in x_np:
    x = mp.mpf(str(xi))
    for _ in range(3):
        pn = mp.legendre(NG, x)
        pn1 = mp.legendre(NG - 1, x)
        dpn = NG * (x * pn - pn1) / (x * x - 1)
        x = x - pn / dpn
    pn = mp.legendre(NG, x)
    pn1 = mp.legendre(NG - 1, x)
    dpn = NG * (x * pn - pn1) / (x * x - 1)
    XS.append(x)
    WS.append(2 / ((1 - x * x) * dpn * dpn))
print('  nodes %.0f s' % (time.time() - t0), flush=True)

U = [mp.mpf('1.25') * (x + 1) for x in XS]
W = [mp.mpf('1.25') * w for w in WS]
print('Phi ...', flush=True)
PHI = [Phi(u) for u in U]
Xi0 = 4 * sum(W[i] * PHI[i] for i in range(NG))
print('Xi(0)  =', mp.nstr(Xi0, 30), flush=True)
print('rel err= %.2e' % float(abs(Xi0 - mp.mpf('0.49712077818831411')) / mp.mpf('0.49712077818831411')), flush=True)

TH = [2 * pi * k / M for k in range(M)]
ZZ = [R * mp.e ** (1j * a) for a in TH]


def contour(t):
    tp = [mp.e ** (t * U[i] ** 2) * W[i] * PHI[i] for i in range(NG)]
    vv = []
    for z in ZZ:
        s = mp.mpf(0)
        for i in range(NG):
            s += tp[i] * mp.cos(z * U[i])
        vv.append(4 * s)
    re = [float(mp.re(mp.log(v))) for v in vv]
    im = list(np.unwrap(np.array([float(mp.im(mp.log(v))) for v in vv])))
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


print('\n   t        min_piv           verdict   sec', flush=True)
rows = []
for tv in [1.55, 1.60, 1.65, 1.70, 1.75, 1.80, 1.85, 1.90]:
    t1 = time.time()
    ps = contour(mp.mpf(str(tv)))
    m = [mp.mpf(mp.re(ps[j] / (ps[0] * Y1 ** j))) for j in range(0, 2 * NH - 1)]
    mn, mx = hankel_piv(m, NH)
    v = 'NOT PD' if mx is None else 'PD'
    print('%6.2f  %16.5e  %-6s  %.0f' % (tv, float(mn), v, time.time() - t1), flush=True)
    rows.append(dict(t=tv, min=float(mn), max=None if mx is None else float(mx)))

json.dump(rows, open(os.path.join(BASE, '_probe_60k_t.json'), 'w'), indent=1)
print('\nsaved _probe_60k_t.json')