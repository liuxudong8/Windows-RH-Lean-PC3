# -*- coding: utf-8 -*-
"""67: t_k 曲线。对 k=20,50,100 从 gamma_k 出发沿 t 向负追踪，找离开实轴的阈值。
若全部 t_k <= 0 且递减到 0，则 t_c = 0；拟合 t_k ~ -C k^{-p} 定 p。
"""
import json
import os
import time
import numpy as np
import mpmath as mp

mp.mp.dps = 40
BASE = r'C:\proj2\_rh14_zeroside'
NG = 800
pi = mp.pi

GG = [mp.mpf(s) for s in json.load(open(os.path.join(BASE, '_probe_47_gammas.json')))]
print('gammas: %d, max = %s' % (len(GG), mp.nstr(GG[-1], 12)), flush=True)


def Phi(u):
    s = mp.mpf(0)
    for n in range(1, 31):
        s += (2 * pi ** 2 * n ** 4 * mp.e ** (mp.mpf(9) / 2 * u)
              - 3 * pi * n ** 2 * mp.e ** (mp.mpf(5) / 2 * u)) \
             * mp.e ** (-pi * n ** 2 * mp.e ** (2 * u))
    return s


t0 = time.time()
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
print('init %.0f s' % (time.time() - t0), flush=True)


def mk(tv):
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


def newton(z, TP, itmax=70):
    for it in range(itmax):
        f = Hval(z, TP)
        df = dHval(z, TP)
        if df == 0:
            return z, it
        dz = f / df
        z = z - dz
        if abs(dz) < mp.mpf(10) ** (-22) * max(mp.mpf(1), abs(z)):
            return z, it
    return z, itmax


TGT = [20, 50, 100]
TG = [round(-0.02 * i, 4) for i in range(0, 141)]   # 0 .. -2.8
RES = {}
for kk in TGT:
    z = mp.mpc(GG[kk - 1], 0)
    hist = []
    stop = None
    for tv in TG:
        TP = mk(mp.mpf(str(tv)))
        zn, it = newton(z, TP)
        re_ = float(mp.re(zn))
        im_ = float(mp.im(zn))
        jump = float(abs(zn - z))
        hist.append(dict(t=tv, re=re_, im=im_, jump=jump, it=it))
        if abs(im_) > 1e-8:
            stop = ('IM', tv, re_, im_)
            break
        if jump > 1.0:
            stop = ('JUMP', tv, re_, im_, jump)
            break
        z = zn
    RES[kk] = dict(stop=stop, hist=hist)
    print('\n[k=%d] %s' % (kk, stop), flush=True)
    for row in hist[-5:]:
        print('   t=%7.2f  re=%13.6f  im=%+.3e  jump=%.4f  it=%d'
              % (row['t'], row['re'], row['im'], row['jump'], row['it']), flush=True)
    json.dump(RES, open(os.path.join(BASE, '_probe_67_tk.json'), 'w'), indent=1)

print('\n=== t_k 汇总 ===')
for kk in TGT:
    print('  t_%-3d : %s' % (kk, RES[kk]['stop']))
print('total %.0f s' % (time.time() - t0))