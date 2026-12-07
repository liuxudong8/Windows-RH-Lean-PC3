# -*- coding: utf-8 -*-
"""69: t_k 曲线 v3。numpy 节点（不精化），GL1200 on [0,1.5]，dps=40。
"""
import json
import os
import time
import numpy as np
import mpmath as mp

mp.mp.dps = 40
BASE = r'C:\proj2\_rh14_zeroside'
NG = 1200
UM = 1.5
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
xn, wn = np.polynomial.legendre.leggauss(NG)
U = [mp.mpf(UM / 2) * (mp.mpf(str(x)) + 1) for x in xn]
W = [mp.mpf(UM / 2) * mp.mpf(str(w)) for w in wn]
PHI = [Phi(u) for u in U]
print('init %.0f s  GL %d on [0,%s]' % (time.time() - t0, NG, UM), flush=True)
print('  node spacing near mid = %.5f' % (UM * np.pi / (2 * NG)), flush=True)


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
        if abs(dz) < mp.mpf(10) ** (-26) * max(mp.mpf(1), abs(z)):
            return z, it, True
    return z, itmax, False


print('\n== 自检 H(gamma_k, t=0) ==', flush=True)
TP0 = mk(mp.mpf(0))
for kk in (1, 10, 20, 30, 50, 100):
    v = Hval(GG[kk - 1], TP0)
    print('  k=%-4d z=%-16s  H=%.3e' % (kk, mp.nstr(GG[kk - 1], 12), float(v)), flush=True)

print('\n== 自检 H(gamma_k) 附近的根（z 扫描符号变化）==', flush=True)
for kk in (50, 100):
    z0 = GG[kk - 1]
    vals = []
    for j in range(-4, 5):
        zz = z0 + mp.mpf(j) * mp.mpf('0.3')
        vals.append((float(zz), float(Hval(zz, TP0))))
    print('  k=%d' % kk, flush=True)
    for zz, vv in vals:
        print('     z=%.3f  H=%+.4e' % (zz, vv), flush=True)

TGT = [20, 50, 100]
TG = [round(-0.02 * i, 4) for i in range(1, 111)]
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
    json.dump(RES, open(os.path.join(BASE, '_probe_69_tk3.json'), 'w'), indent=1)

print('\n=== t_k ===')
for kk in TGT:
    s = RES[kk]
    if s:
        print('  k=%-4d  临界 t=%-7s  前一格 re=%.4f' % (kk, s['t'], s['prev'][1]))
    else:
        print('  k=%-4d  未到临界（t 降到 -2.2 仍实）' % kk)
print('total %.0f s' % (time.time() - t0))