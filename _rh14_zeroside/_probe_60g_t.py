# -*- coding: utf-8 -*-
"""60g: 围道 p_j(t) -> 归一化矩 -> Hankel 正定，扫 t 找 t*。

m_j = p_{j+1}(t) / (p_1(t) * y1^j),  y1 = 1/gamma_1^2
H_t 零点全实 <=> Hankel(m) 正定
"""
import json
import os
import time
import numpy as np
import mpmath as mp

mp.mp.dps = 40
BASE = r'C:\proj2\_rh14_zeroside'
pi = mp.pi
UMax = mp.mpf('2.5')
Y1 = mp.mpf('0.005005244123594116078809401')     # 1/gamma_1^2


def Phi(u):
    s = mp.mpf(0)
    for n in range(1, 31):
        s += (2 * pi ** 2 * n ** 4 * mp.e ** (mp.mpf(9) / 2 * u)
              - 3 * pi * n ** 2 * mp.e ** (mp.mpf(5) / 2 * u)) \
             * mp.e ** (-pi * n ** 2 * mp.e ** (2 * u))
    return s


def Ht(z, t):
    f = lambda u: mp.e ** (t * u ** 2) * Phi(u) * mp.cos(z * u)
    return 4 * mp.quad(f, [0, UMax])


R = mp.mpf(12)
M = 128
NJ = 13          # p_1..p_13
NH = 6           # Hankel 阶


def contour(tt):
    th = [2 * pi * k / M for k in range(M)]
    zz = [R * mp.e ** (1j * a) for a in th]
    vv = [Ht(z, tt) for z in zz]
    re = np.array([float(mp.re(mp.log(v))) for v in vv])
    im = np.array([float(mp.im(mp.log(v))) for v in vv])
    im = np.unwrap(im)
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


print('   t     p_1(t)                min_piv           max_piv        verdict')
rows = []
for tv in [0.0, 0.05, 0.10, 0.15, 0.20, 0.30, 0.50]:
    t0 = time.time()
    t = mp.mpf(str(tv))
    ps = contour(t)
    m = [ps[j] / (ps[0] * Y1 ** j) for j in range(0, 2 * NH - 1)]
    m = [mp.mpf(mp.re(x)) for x in m]
    mn, mx = hankel_piv(m, NH)
    verdict = 'PD' if mx is not None else 'NOT PD'
    if mx is None:
        print('%5.2f  %20s  %16.6e   ---           %s   (%.0fs)'
              % (tv, mp.nstr(mp.re(ps[0]), 10), float(mn), verdict, time.time() - t0))
    else:
        print('%5.2f  %20s  %16.6e  %16.6e  %s   (%.0fs)'
              % (tv, mp.nstr(mp.re(ps[0]), 10), float(mn), float(mx), verdict, time.time() - t0))
    rows.append(dict(t=tv, p1=float(mp.re(ps[0])), min=None if mn is None else float(mn),
                     max=None if mx is None else float(mx)))

json.dump(rows, open(os.path.join(BASE, '_probe_60g_t.json'), 'w'), indent=1)
print('\nsaved _probe_60g_t.json')