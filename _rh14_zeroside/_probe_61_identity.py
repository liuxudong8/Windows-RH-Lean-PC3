# -*- coding: utf-8 -*-
"""61: 判定 t* = 1.82 的物理身份。

A. 实轴符号计数：H_t 在 z in [0,120] 上的符号变化次数 (= 实数零点个数)
B. 复零点 Newton + t-continuation：从 gamma_k 出发，记录 Re/Im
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

GAM = [14.134725141734693790, 21.022039638771554993, 25.010857580145688763,
       30.424876125859513210, 32.935061587739189691, 37.586178158825671257,
       40.918719012147495187, 43.327073280914999519, 48.005150881167159727,
       49.773832477672302182, 52.970321477714460644, 56.446247697063394809]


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
print('  nodes %.0f s' % (time.time() - t0), flush=True)
PHI = [Phi(u) for u in U]
print('  phi   %.0f s' % (time.time() - t0), flush=True)

Uf = np.array([float(u) for u in U])
WF = np.array([float(w) for w in W])
PF = np.array([float(p) for p in PHI])
Xi0 = 4 * float(np.dot(WF, PF))
print('Xi(0) = %.17g' % Xi0, flush=True)

# ================= A. 实轴符号计数 =================
print('\n=== A. sign changes on real axis, z in [0,120] ===', flush=True)
zs = np.arange(0.0, 120.0, 0.02)
resA = []
for tv in [0.0, 0.5, 1.0, 1.5, 1.70, 1.80, 1.82, 1.85, 1.90, 2.0, 2.5, 3.0]:
    e = np.exp(tv * Uf ** 2)
    c = WF * PF * e
    h = 4.0 * (np.cos(np.outer(zs, Uf)) @ c)
    s = np.where(h >= 0.0, 1, -1)
    idx = np.where(np.diff(s) != 0)[0]
    zc = (zs[idx] + zs[idx + 1]) / 2.0
    print('t=%5.2f  n=%3d  head: %s' % (
        tv, len(idx), ' '.join('%.3f' % v for v in zc[:10])), flush=True)
    resA.append(dict(t=tv, n=int(len(idx)),
                     z=[round(float(v), 4) for v in zc]))
json.dump(resA, open(os.path.join(BASE, '_probe_61_sign.json'), 'w'), indent=1)

# ================= B. 复零点 Newton =================
print('\n=== B. complex zeros by Newton continuation ===', flush=True)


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
            return z, False
        dz = f / df
        z = z - dz
        if abs(dz) < mp.mpf(10) ** (-22) * max(mp.mpf(1), abs(z)):
            return z, True
    return z, False


def make_tp(tv):
    return [W[i] * PHI[i] * mp.e ** (tv * U[i] ** 2) for i in range(NG)]


TG = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.5, 1.6, 1.7, 1.75,
      1.80, 1.82, 1.85, 1.90, 2.0, 2.2, 2.5, 3.0]

zcur = [mp.mpc(g, 0) for g in GAM]
rows = []
for tv in TG:
    TP = make_tp(mp.mpf(str(tv)))
    out = []
    for k in range(len(GAM)):
        z, ok = newton(zcur[k], TP)
        out.append((z, ok))
        zcur[k] = z
    line = []
    for k, (z, ok) in enumerate(out):
        line.append('%.6f%+.2e' % (float(mp.re(z)), float(mp.im(z))))
    print('t=%5.2f  ' % tv + '  '.join(line), flush=True)
    rows.append(dict(t=tv,
                     re=[float(mp.re(z)) for z, _ in out],
                     im=[float(mp.im(z)) for z, _ in out],
                     ok=[bool(ok) for _, ok in out]))
    json.dump(rows, open(os.path.join(BASE, '_probe_61_complex.json'), 'w'), indent=1)

maxim = max(abs(r['im'][k]) for r in rows for k in range(len(GAM)))
print('\nmax |Im| over all t and all tracked zeros = %.3e' % maxim, flush=True)
print('total time %.0f s' % (time.time() - t0))