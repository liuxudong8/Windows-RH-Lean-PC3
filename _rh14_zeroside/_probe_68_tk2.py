# -*- coding: utf-8 -*-
"""68: t_k 曲线 v2。GL2000 限定 [0,1.5]，dps=50，提高 z~10^2 的振荡积分精度。
对 k=20,50,100 从 gamma_k 沿 t 向负追踪，找临界（不收敛/跳根/出现虚部）。
"""
import json
import os
import time
import numpy as np
import mpmath as mp

mp.mp.dps = 50
BASE = r'C:\proj2\_rh14_zeroside'
NG = 2000
UM = mp.mpf('1.5')
pi = mp.pi

GG = [mp.mpf(s) for s in json.load(open(os.path.join(BASE, '_probe_47_gammas.json')))]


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
H = UM / 2
U = [H * (x + 1) for x in XS]
W = [H * w for w in WS]
PHI = [Phi(u) for u in U]
print('init %.0f s  (GL %d on [0,%s])' % (time.time() - t0, NG, UM), flush=True)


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
            return z, it, False
        dz = f / df
        z = z - dz
        if abs(dz) < mp.mpf(10) ** (-30) * max(mp.mpf(1), abs(z)):
            return z, it, True
    return z, itmax, False


# 自检：t=0 时 H(gamma_k) 应近 0
print('\n== 自检 H(gamma_k, t=0) ==', flush=True)
TP0 = mk(mp.mpf(0))
for kk in (1, 10, 20, 30, 50, 100):
    v = Hval(GG[kk - 1], TP0)
    print('  k=%-4d z=%-18s  H=%.3e' % (kk, mp.nstr(GG[kk - 1], 12), float(v)), flush=True)

TGT = [20, 50, 100]
TG = [round(-0.02 * i, 4) for i in range(1, 111)]   # -0.02 .. -2.2
RES = {}
for kk in TGT:
    z = mp.mpc(GG[kk - 1], 0)
    prev = (0.0, float(GG[kk - 1]), 0.0)
    stop = None
    for tv in TG:
        TP = mk(mp.mpf(str(tv)))
        zn, it, ok = newton(z, TP)
        re_ = float(mp.re(zn))
        im_ = float(mp.im(zn))
        jump = float(abs(zn - z))
        if (not ok) or jump > 0.5 or abs(im_) > 1e-7:
            stop = dict(t=tv, prev=prev, re=re_, im=im_, jump=jump, it=it, ok=ok)
            break
        z = zn
        prev = (tv, re_, im_)
    RES[kk] = stop
    print('\n[k=%d] stop=%s' % (kk, stop), flush=True)
    json.dump(RES, open(os.path.join(BASE, '_probe_68_tk2.json'), 'w'), indent=1)

print('\n=== t_k ===')
for kk in TGT:
    s = RES[kk]
    print('  t_%-3d : 临界 t=%s  (前一格 re=%.4f im=%.1e)' % (kk, s['t'] if s else None,
          s['prev'][1], s['prev'][2]) if s else '  t_%-3d : 未临界' % kk)
print('total %.0f s' % (time.time() - t0))