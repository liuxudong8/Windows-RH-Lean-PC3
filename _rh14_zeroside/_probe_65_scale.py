# -*- coding: utf-8 -*-
"""65: 定死 Phi 与 Xi 的 Fourier 常数，并测标准 H_lambda 在 lambda<0 的行为。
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


def Phi_std(u):
    s = mp.mpf(0)
    for n in range(1, 31):
        s += (2 * pi ** 2 * n ** 4 * mp.e ** (9 * u)
              - 3 * pi * n ** 2 * mp.e ** (5 * u)) * mp.e ** (-pi * n ** 2 * mp.e ** (4 * u))
    return s


def Phi_mine(u):
    s = mp.mpf(0)
    for n in range(1, 31):
        s += (2 * pi ** 2 * n ** 4 * mp.e ** (mp.mpf(9) / 2 * u)
              - 3 * pi * n ** 2 * mp.e ** (mp.mpf(5) / 2 * u)) * mp.e ** (-pi * n ** 2 * mp.e ** (2 * u))
    return s


def Xi(z):
    """Xi(z) = xi(1/2 + i z)."""
    s = mp.mpf('0.5') + 1j * z
    v = mp.mpf('0.5') * s * (s - 1) * pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)
    return mp.re(v)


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

# std 用 [0,2.5]（Phi_std 在 u>1.5 已到 1e-100 量级）
U = [mp.mpf('1.25') * (x + 1) for x in XS]
W = [mp.mpf('1.25') * w for w in WS]
PS = [Phi_std(u) for u in U]
print('init %.0f s' % (time.time() - t0), flush=True)


def I_std(z, lam=mp.mpf(0)):
    s = mp.mpf(0)
    for i in range(NG):
        s += W[i] * PS[i] * mp.e ** (lam * U[i] ** 2) * mp.cos(z * U[i])
    return s


print('\n== 常数核对 ==')
print('%6s %18s %18s %14s %14s' % ('z', 'I_std(z)', 'Xi(z)', 'I/Xi(z)', 'I/Xi(z/2)'))
for zz in ['0', '3', '6', '9', '12']:
    z = mp.mpf(zz)
    Iz = I_std(z)
    Xz = Xi(z)
    Xh = Xi(z / 2) if z != 0 else Xi(mp.mpf(0))
    print('%6s %18.10e %18.10e %14.8f %14.8f'
          % (zz, float(Iz), float(Xz), float(Iz / Xz), float(Iz / Xh)))

print('\nXi(0) = %.15f' % float(Xi(mp.mpf(0))))
json.dump(dict(
    Xi0=float(Xi(mp.mpf(0))),
    I0=float(I_std(mp.mpf(0))),
    ratio_z0=float(I_std(mp.mpf(0)) / Xi(mp.mpf(0)))),
    open(os.path.join(BASE, '_probe_65_const.json'), 'w'), indent=1)


# ---- 标准 H_lambda 在 lambda<0 的零点 ----
def Hstd(z, lam):
    s = mp.mpf(0)
    for i in range(NG):
        s += W[i] * PS[i] * mp.e ** (lam * U[i] ** 2) * mp.cos(z * U[i])
    return s


def dHstd(z, lam):
    s = mp.mpf(0)
    for i in range(NG):
        s -= W[i] * PS[i] * mp.e ** (lam * U[i] ** 2) * U[i] * mp.sin(z * U[i])
    return s


def newton(z, lam, itmax=90):
    for _ in range(itmax):
        f = Hstd(z, lam)
        df = dHstd(z, lam)
        if df == 0:
            return z
        dz = f / df
        z = z - dz
        if abs(dz) < mp.mpf(10) ** (-25) * max(mp.mpf(1), abs(z)):
            return z
    return z


GAM = ['14.134725141734693790', '21.022039638771554993',
       '25.010857580145688763', '30.424876125859513210']
LAMS = ['0', '-0.05', '-0.1', '-0.2', '-0.5', '-1.0']

print('\n== 标准 H_lambda 零点（std 尺度，零点应在 2*gamma_k 附近）==')
zcur = [mp.mpc(2 * mp.mpf(g), 0) for g in GAM]
rows = []
for ls in LAMS:
    lam = mp.mpf(ls)
    out = [newton(zcur[k], lam) for k in range(len(GAM))]
    zcur = out
    print('lam=%6s  ' % ls + '  '.join('%.4f%+.2e' % (float(mp.re(z)), float(mp.im(z))) for z in out), flush=True)
    rows.append(dict(lam=ls, re=[float(mp.re(z)) for z in out], im=[float(mp.im(z)) for z in out]))

json.dump(rows, open(os.path.join(BASE, '_probe_65_std.json'), 'w'), indent=1)
print('\ntotal %.0f s' % (time.time() - t0))