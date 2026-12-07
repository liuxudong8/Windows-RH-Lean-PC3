# -*- coding: utf-8 -*-
"""75f：固定 a = gamma(1+eps)，扫 b 找临界 b*，delta = b*sqrt(1-(gamma/a)^2)"""
import json
import time
import mpmath as mp

with open(r'C:\proj2\_rh14_zeroside\_probe_47_gammas.json', 'r', encoding='utf-8') as f:
    G = [mp.mpf(str(s)) for s in json.load(f)]

mp.mp.dps = 20
EPS = mp.mpf('1e-4')
SCALE = mp.sqrt(1 - 1 / (1 + EPS) ** 2)


def Xi(z):
    s = mp.mpf(1) / 2 + mp.mpc(0, 1) * z
    return mp.mpf(1) / 2 * s * (s - 1) * mp.power(mp.pi, -s / 2) * mp.gamma(s / 2) * mp.zeta(s)


def Xi_s(z, d):
    return Xi(z - mp.mpc(0, 1) * d)


def wind(a, b, M, shift):
    args = []
    step = 2 * mp.pi / M
    for k in range(M):
        th = step * k
        z = a * mp.cos(th) + mp.mpc(0, 1) * b * mp.sin(th)
        v = Xi_s(z, shift) if shift is not None else Xi(z)
        args.append(mp.arg(v))
    tot = mp.mpf(0)
    twopi = 2 * mp.pi
    for k in range(1, M):
        d = args[k] - args[k - 1]
        while d > mp.pi:
            d -= twopi
        while d < -mp.pi:
            d += twopi
        tot += d
    d = args[0] - args[-1]
    while d > mp.pi:
        d -= twopi
    while d < -mp.pi:
        d += twopi
    tot += d
    return tot / twopi


def nb(a):
    return max(160, int(10 * float(a)))


T_LO = mp.mpf(-5)   # b = 1e-5
T_HI = mp.mpf(1)    # b = 1e1


def crit_b(g, shift):
    a = g * (1 + EPS)
    M = nb(a)
    n_hi = wind(a, mp.power(10, T_HI), M, shift)
    if abs(n_hi - 2) > 0.5:
        return None, 'n(hi)=%s' % mp.nstr(n_hi, 4)
    n_lo = wind(a, mp.power(10, T_LO), M, shift)
    if abs(n_lo - 2) < 0.5:
        return mp.power(10, T_LO), 'upper-bound'
    if abs(n_lo) > 0.5:
        return None, 'n(lo)=%s' % mp.nstr(n_lo, 4)
    lo, hi = T_LO, T_HI
    for _ in range(40):
        mid = (lo + hi) / 2
        if abs(wind(a, mp.power(10, mid), M, shift)) < 1:
            lo = mid
        else:
            hi = mid
    return mp.power(10, (lo + hi) / 2), 'ok'


t0 = time.time()
print('eps = 1e-4,  scale = sqrt(1-(gamma/a)^2) = %s' % mp.nstr(SCALE, 8))
print('b 下限 1e-5 对应 delta 下限 = %s' % mp.nstr(mp.mpf('1e-5') * SCALE, 3))
print()
print('=== 真 Xi ===')
print('  k    gamma_k         b*               delta_est')
for k in range(20):
    g = G[k]
    b, st = crit_b(g, None)
    if b is None:
        print('%3d  %s  FAIL %s' % (k + 1, mp.nstr(g, 10), st))
    elif st == 'upper-bound':
        print('%3d  %s  < %s' % (k + 1, mp.nstr(g, 10), mp.nstr(b * SCALE, 3)))
    else:
        print('%3d  %s  %-16s %s' % (k + 1, mp.nstr(g, 10), mp.nstr(b, 8), mp.nstr(b * SCALE, 4)))

print()
print('=== 阳性对照 delta=0.02 (理论 b* = 0.02/scale = %s) ===' % mp.nstr(mp.mpf('0.02') / SCALE, 6))
for k in range(5):
    g = G[k]
    b, st = crit_b(g, mp.mpf('0.02'))
    if b is None:
        print('%3d  %s  FAIL %s' % (k + 1, mp.nstr(g, 10), st))
    elif st == 'upper-bound':
        print('%3d  %s  < %s' % (k + 1, mp.nstr(g, 10), mp.nstr(b * SCALE, 3)))
    else:
        print('%3d  %s  %-16s %s' % (k + 1, mp.nstr(g, 10), mp.nstr(b, 8), mp.nstr(b * SCALE, 6)))

print()
print('耗时 %.1f s' % (time.time() - t0))