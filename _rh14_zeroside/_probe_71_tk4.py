# -*- coding: utf-8 -*-
"""71: t_k 在可测区 k<=10。自写 Legendre 递推精化节点，GL2000，dps=45。
思路：t_k 与相邻零点间距 d_k 的关系（de Bruijn 的零点合并图像）。
"""
import json
import os
import time
import numpy as np
import mpmath as mp

mp.mp.dps = 45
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


def leg_nodes(N):
    x_np, _ = np.polynomial.legendre.leggauss(N)
    res = []
    for xi in x_np:
        x = mp.mpf(str(xi))
        for _ in range(2):
            p0, p1 = mp.mpf(1), x
            for j in range(2, N + 1):
                p0, p1 = p1, ((2 * j - 1) * x * p1 - (j - 1) * p0) / j
            pn = p1
            dpn = N * (x * pn - p0) / (x * x - 1)
            x = x - pn / dpn
        p0, p1 = mp.mpf(1), x
        for j in range(2, N + 1):
            p0, p1 = p1, ((2 * j - 1) * x * p1 - (j - 1) * p0) / j
        pn = p1
        dpn = N * (x * pn - p0) / (x * x - 1)
        res.append((x, 2 / ((1 - x * x) * dpn * dpn)))
    return res


t0 = time.time()
NODES = leg_nodes(NG)
H = UM / 2
U = [H * (x + 1) for x, w in NODES]
W = [H * w for x, w in NODES]
PHI = [Phi(u) for u in U]
print('init %.0f s  GL %d on [0,1.5]  dps=%d' % (time.time() - t0, NG, mp.mp.dps), flush=True)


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


def newton(z, TP, itmax=60):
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


print('\n== 自检 H(gamma_k,0) ==', flush=True)
TP0 = mk(mp.mpf(0))
for kk in (1, 2, 3, 5, 8, 10):
    v = Hval(GG[kk - 1], TP0)
    print('  k=%-3d z=%-16s H=%+.3e' % (kk, mp.nstr(GG[kk - 1], 12), float(v)), flush=True)

TGT = [1, 2, 3, 4, 5, 6, 8, 10]
TG = [round(-0.01 * i, 3) for i in range(1, 101)]   # -0.01 .. -1.0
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
        if (not ok) or jump > 0.3 or abs(im_) > 1e-9:
            stop = dict(t=tv, prev=prev, re=re_, im=im_, jump=jump, it=it, ok=ok)
            break
        z = zn
        prev = (tv, re_, im_)
    RES[kk] = stop
    s = stop
    print('[k=%2d] %s' % (kk, ('临界 t=%s  prev re=%.4f' % (s['t'], s['prev'][1])) if s else '未临界(-1.0内全实)'), flush=True)
    json.dump(RES, open(os.path.join(BASE, '_probe_71_tk4.json'), 'w'), indent=1)

print('\n=== t_k 与间距 ===')
print('%4s %14s %10s %10s %12s' % ('k', 'gamma_k', 'd_k', 't_k', 't_k/d_k^2'))
for kk in TGT:
    s = RES[kk]
    d = float(GG[kk] - GG[kk - 1])
    tk = s['t'] if s else None
    ratio = ('%.5f' % (tk / (d * d))) if (tk and d) else '-'
    print('%4d %14.5f %10.4f %10s %12s' % (kk, float(GG[kk - 1]), d, tk, ratio))
print('total %.0f s' % (time.time() - t0))