# -*- coding: utf-8 -*-
"""60j: 换指数形式，看 t* 怎么动。

mode 1: e^{ t u^2 }    (基线, 已知 t*=-3.10)
mode 2: e^{ t u^2/2 }  (t 缩放 2  -> 预测 t*=-6.20)
mode 3: e^{-t u^2 }    (t 反号    -> 预测 t*=+3.10)
mode 4: e^{ 14 t u^2 } (t 缩放 1/14 -> 预测 t*=-0.221)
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
U = [mp.mpf('1.25') * (x + 1) for x in XS]
W = [mp.mpf('1.25') * w for w in WS]
PHI = [Phi(u) for u in U]
TH = [2 * pi * k / M for k in range(M)]
ZZ = [R * mp.e ** (1j * a) for a in TH]


def contour(t, mode):
    if mode == 1:
        tp = [mp.e ** (t * U[i] ** 2) * W[i] * PHI[i] for i in range(NG)]
    elif mode == 2:
        tp = [mp.e ** (t * U[i] ** 2 / 2) * W[i] * PHI[i] for i in range(NG)]
    elif mode == 3:
        tp = [mp.e ** (-t * U[i] ** 2) * W[i] * PHI[i] for i in range(NG)]
    else:
        tp = [mp.e ** (14 * t * U[i] ** 2) * W[i] * PHI[i] for i in range(NG)]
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


def scan(mode, grid, label):
    print('\n--- mode %s : %s ---' % (mode, label))
    print('   t        min_piv          verdict')
    rows = []
    for tv in grid:
        ps = contour(mp.mpf(str(tv)), mode)
        m = [mp.mpf(mp.re(ps[j] / (ps[0] * Y1 ** j))) for j in range(0, 2 * NH - 1)]
        mn, mx = hankel_piv(m, NH)
        v = 'NOT PD' if mx is None else 'PD'
        print('%6.2f  %15.5e  %s' % (tv, float(mn), v))
        rows.append(dict(t=tv, min=float(mn), max=None if mx is None else float(mx)))
    return rows


all_rows = {}
all_rows['m2'] = scan(2, [-7.0, -6.5, -6.2, -6.0, -5.5, -4.0], 'e^{t u^2/2}')
all_rows['m3'] = scan(3, [2.0, 2.5, 2.8, 3.0, 3.2, 3.5, 4.0], 'e^{-t u^2}')
all_rows['m4'] = scan(4, [-0.30, -0.25, -0.22, -0.20, -0.15, -0.10], 'e^{14 t u^2}')

json.dump(all_rows, open(os.path.join(BASE, '_probe_60j_modes.json'), 'w'), indent=1)
print('\nsaved _probe_60j_modes.json')