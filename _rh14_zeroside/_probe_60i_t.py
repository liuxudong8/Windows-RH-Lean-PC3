# -*- coding: utf-8 -*-
"""60i: M=1024, N=10, 高精度 Gauss-Legendre 节点，定位 t*。

关键：节点用 mp 精化（双精度初值 + Newton），Phi 也用 mp，
使 p_j 精度受限只在围道混叠 e^{-cM} 和 40~70 位工作精度。
"""
import json
import os
import time
import numpy as np
import mpmath as mp

mp.mp.dps = 70
BASE = r'C:\proj2\_rh14_zeroside'
pi = mp.pi
Y1 = mp.mpf('0.005005244123594116078809401')
NG = 400
R = mp.mpf(12)
M = 1024
NJ = 20
NH = 8


def Phi(u):
    s = mp.mpf(0)
    for n in range(1, 31):
        s += (2 * pi ** 2 * n ** 4 * mp.e ** (mp.mpf(9) / 2 * u)
              - 3 * pi * n ** 2 * mp.e ** (mp.mpf(5) / 2 * u)) \
             * mp.e ** (-pi * n ** 2 * mp.e ** (2 * u))
    return s


print('building %d-point Gauss-Legendre in 70 dps ...' % NG)
t0 = time.time()
x_np, _ = np.polynomial.legendre.leggauss(NG)
XS, WS = [], []
for xi in x_np:
    x = mp.mpf(str(xi))
    for _ in range(10):
        pn = mp.legendre(NG, x)
        pn1 = mp.legendre(NG - 1, x)
        dpn = NG * (x * pn - pn1) / (x * x - 1)
        x = x - pn / dpn
    pn = mp.legendre(NG, x)
    pn1 = mp.legendre(NG - 1, x)
    dpn = NG * (x * pn - pn1) / (x * x - 1)
    XS.append(x)
    WS.append(2 / ((1 - x * x) * dpn * dpn))
print('  nodes done in %.1f s' % (time.time() - t0))

U = [mp.mpf('1.25') * (x + 1) for x in XS]
W = [mp.mpf('1.25') * w for w in WS]
print('precomputing Phi ...')
PHI = [Phi(u) for u in U]
Xi0 = 4 * sum(W[i] * PHI[i] for i in range(NG))
print('Xi(0) =', mp.nstr(Xi0, 25))
print('err   = %.2e' % float(abs(Xi0 - mp.mpf('0.49712077818831411')) / mp.mpf('0.49712077818831411')))

TH = [2 * pi * k / M for k in range(M)]
ZZ = [R * mp.e ** (1j * a) for a in TH]


def Ht_vec(t):
    tp = [mp.e ** (t * U[i] ** 2) * W[i] * PHI[i] for i in range(NG)]
    out = []
    for z in ZZ:
        s = mp.mpf(0)
        for i in range(NG):
            s += tp[i] * mp.cos(z * U[i])
        out.append(4 * s)
    return out


def contour(t):
    vv = Ht_vec(t)
    re = [float(mp.re(mp.log(v))) for v in vv]
    im = [float(mp.im(mp.log(v))) for v in vv]
    im = list(np.unwrap(np.array(im)))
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


print('\n   t        p_1(t)                min_piv          verdict    sec')
rows = []
for tv in [-3.25, -3.22, -3.20, -3.18, -3.15, -3.12, -3.10, -3.05]:
    t1 = time.time()
    t = mp.mpf(str(tv))
    ps = contour(t)
    m = [mp.mpf(mp.re(ps[j] / (ps[0] * Y1 ** j))) for j in range(0, 2 * NH - 1)]
    mn, mx = hankel_piv(m, NH)
    v = 'NOT PD' if mx is None else 'PD'
    print('%6.2f  %22s  %15.5e  %-6s  %.0f'
          % (tv, mp.nstr(mp.re(ps[0]), 10), float(mn), v, time.time() - t1))
    rows.append(dict(t=tv, p1=float(mp.re(ps[0])), min=float(mn), max=None if mx is None else float(mx)))

json.dump(rows, open(os.path.join(BASE, '_probe_60i_t.json'), 'w'), indent=1)
print('\nsaved _probe_60i_t.json')