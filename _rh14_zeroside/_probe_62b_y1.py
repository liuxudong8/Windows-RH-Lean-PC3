# -*- coding: utf-8 -*-
"""62b: 用实测 gamma1(t) 作初值，分离两个成因。
   B: R=8,  y1=y1(t)   -> 全程远离零点，能测到 t=3
   C: R=12, y1=y1(t)   -> 只测到 t=1.85，看围道交叉前是否已翻负
对照 A 用 _probe_60k_t.json 已有数据（R=12, y1 固定）。
"""
import json
import os
import time
import numpy as np
import mpmath as mp

mp.mp.dps = 60
BASE = r'C:\proj2\_rh14_zeroside'
NG = 800
M = 2048
NJ = 16
NH = 8
pi = mp.pi

# 实测 gamma1(t)，来自 _probe_61_complex.json
G1T = {0.0: '14.13472514', 1.0: '12.993691', 1.5: '12.437552',
       1.7: '12.217929', 1.8: '12.108739', 1.85: '12.054301',
       1.9: '11.999969', 2.0: '11.891621', 2.5: '11.356355',
       3.0: '10.832205'}


def Phi(u):
    s = mp.mpf(0)
    for n in range(1, 31):
        s += (2 * pi ** 2 * n ** 4 * mp.e ** (mp.mpf(9) / 2 * u)
              - 3 * pi * n ** 2 * mp.e ** (mp.mpf(5) / 2 * u)) \
             * mp.e ** (-pi * n ** 2 * mp.e ** (2 * u))
    return s


t0 = time.time()
print('GL nodes ...', flush=True)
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
U = [mp.mpf('1.25') * (x + 1) for x in XS]
W = [mp.mpf('1.25') * w for w in WS]
PHI = [Phi(u) for u in U]
print('  init %.0f s' % (time.time() - t0), flush=True)

TH = [2 * pi * k / M for k in range(M)]


def make_tp(tv):
    return [W[i] * PHI[i] * mp.e ** (tv * U[i] ** 2) for i in range(NG)]


def Hval(z, TP):
    s = mp.mpf(0)
    for i in range(NG):
        s += TP[i] * mp.cos(z * U[i])
    return 4 * s


def dHval(z, TP):
    s = mp.mpf(0)
    for i in range(NG):
        s -= TP[i] * U[i] * mp.sin(z * U[i])
    return 4 * s


def newton(z, TP, itmax=60):
    for _ in range(itmax):
        f = Hval(z, TP)
        df = dHval(z, TP)
        if df == 0:
            return z
        dz = f / df
        z = z - dz
        if abs(dz) < mp.mpf(10) ** (-30) * max(mp.mpf(1), abs(z)):
            return z
    return z


def contour(TP, R):
    vv = [Hval(R * mp.e ** (1j * a), TP) for a in TH]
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
                    return val, None, piv
                L[i][i] = mp.sqrt(val)
            else:
                L[i][j] = val / L[j][j]
    return min(piv), max(piv), piv


out = {}

for tag, R, tlist in (('B_R8_y1t', mp.mpf(8),
                       [0.0, 1.0, 1.5, 1.7, 1.8, 1.85, 1.9, 2.0, 2.5, 3.0]),
                      ('C_R12_y1t', mp.mpf(12),
                       [0.0, 1.5, 1.7, 1.8, 1.85])):
    print('\n===== %s  R=%s =====' % (tag, R), flush=True)
    rows = []
    for tv in tlist:
        t1 = time.time()
        TP = make_tp(mp.mpf(str(tv)))
        z1 = newton(mp.mpc(mp.mpf(G1T[tv]), 0), TP)
        g1 = mp.re(z1)
        y1 = 1 / g1 ** 2
        ps = contour(TP, R)
        m = [mp.re(ps[j] / (ps[0] * y1 ** j)) for j in range(0, 2 * NH - 1)]
        mn, mx, piv = hankel_piv(m, NH)
        v = 'NOT PD' if mx is None else 'PD'
        print('t=%5.2f g1=%10.6f y1=%.6e min=%13.5e %-6s m_inf=%.6f  %.0fs'
              % (tv, float(g1), float(y1), float(mn), v, float(m[-1]),
                 time.time() - t1), flush=True)
        rows.append(dict(t=tv, g1=float(g1), y1=float(y1),
                         minpiv=float(mn), pd=(mx is not None),
                         m=[float(x) for x in m],
                         piv=[float(x) for x in piv]))
    out[tag] = rows
    json.dump(out, open(os.path.join(BASE, '_probe_62b_y1.json'), 'w'), indent=1)

print('\nsaved   total %.0f s' % (time.time() - t0))