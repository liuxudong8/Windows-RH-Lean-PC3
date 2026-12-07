# -*- coding: utf-8 -*-
"""75c：缠绕数对精度与采样密度的真实依赖"""
import json
import mpmath as mp

with open(r'C:\proj2\_rh14_zeroside\_probe_47_gammas.json', 'r', encoding='utf-8') as f:
    G = [float(s) for s in json.load(f)]


def Xi(z):
    s = mp.mpf(1) / 2 + mp.mpc(0, 1) * z
    return mp.mpf(1) / 2 * s * (s - 1) * mp.power(mp.pi, -s / 2) * mp.gamma(s / 2) * mp.zeta(s)


def winding(R, M, dps):
    mp.mp.dps = max(dps, 15)
    args = []
    for k in range(M):
        th = 2 * mp.pi * k / M
        args.append(mp.arg(Xi(R * mp.exp(mp.mpc(0, 1) * th))))
    tot = mp.mpf(0)
    for k in range(1, M):
        d = args[k] - args[k - 1]
        while d > mp.pi:
            d -= 2 * mp.pi
        while d < -mp.pi:
            d += 2 * mp.pi
        tot += d
    d = args[0] - args[-1]
    while d > mp.pi:
        d -= 2 * mp.pi
    while d < -mp.pi:
        d += 2 * mp.pi
    tot += d
    return tot / (2 * mp.pi)


for R, M in ((20, 256), (30, 256), (60, 512), (100, 1024)):
    exp_ = 2 * len([g for g in G if g < R])
    print('R=%d  expected=%d   0.34R=%.1f' % (R, exp_, 0.3407 * R))
    for dps in (2, 3, 4, 5, 6, 8, 10, 15, 20):
        try:
            w = winding(R, M, dps)
            print('   dps=%2d  wind=%-10s err=%s' % (dps, mp.nstr(w, 7), mp.nstr(w - exp_, 3)))
        except Exception as e:
            print('   dps=%2d  FAIL %s' % (dps, e))
    print()