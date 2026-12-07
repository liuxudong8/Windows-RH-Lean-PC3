# -*- coding: utf-8 -*-
"""66: t<0 追 20 个零点。若 Lambda>=0，t 略<0 时第 7..20 个中至少一个 Im!=0。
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

GAM20 = ['14.134725141734693790', '21.022039638771554993', '25.010857580145688763',
         '30.424876125859513210', '32.935061587739189691', '37.586178158825671257',
         '40.918719012147495187', '43.327073280914999519', '48.005150881167159727',
         '49.773832477672302182', '52.970321477714460644', '56.446247697063394804',
         '59.347044002602353079', '60.831778524609809844', '65.112544048081606660',
         '67.079810529494173714', '69.546401711173979252', '72.067157674481907582',
         '75.704690699083933168', '77.144840068874805372']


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


def newton(z, TP, itmax=90):
    for _ in range(itmax):
        f = Hval(z, TP)
        df = dHval(z, TP)
        if df == 0:
            return z
        dz = f / df
        z = z - dz
        if abs(dz) < mp.mpf(10) ** (-25) * max(mp.mpf(1), abs(z)):
            return z
    return z


TG = [0.0, -0.02, -0.05, -0.10, -0.20, -0.50]
zcur = [mp.mpc(mp.mpf(g), 0) for g in GAM20]
rows = []
for tv in TG:
    TP = mk(mp.mpf(str(tv)))
    out = [newton(zcur[k], TP) for k in range(len(GAM20))]
    zcur = out
    ims = [float(mp.im(z)) for z in out]
    nz = sum(1 for v in ims if abs(v) > 1e-12)
    print('t=%6.2f  #Im!=0: %2d   max|Im|=%.3e' % (tv, nz, max(abs(v) for v in ims)), flush=True)
    if nz:
        for k in range(len(GAM20)):
            if abs(ims[k]) > 1e-12:
                print('     k=%2d  z=%.6f%+.4e' % (k + 1, float(mp.re(out[k])), ims[k]), flush=True)
    rows.append(dict(t=tv, re=[float(mp.re(z)) for z in out], im=ims))
    json.dump(rows, open(os.path.join(BASE, '_probe_66_far.json'), 'w'), indent=1)

allim = max(abs(v) for r in rows for v in r['im'])
print('\nGLOBAL max|Im| over 20 zeros x 6 t = %.3e' % allim)
print('total %.0f s' % (time.time() - t0))