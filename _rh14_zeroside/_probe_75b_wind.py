# -*- coding: utf-8 -*-
"""75b：缠绕数的采样密度收敛——成本阶的第二个因子"""
import mpmath as mp

GAMMAS = [14.134725141734693, 21.022039638771555, 25.010857580145688,
          30.424876125859513, 32.935061587739190, 37.586178158825671]


def Xi(z):
    s = mp.mpf(1) / 2 + mp.mpc(0, 1) * z
    return mp.mpf(1) / 2 * s * (s - 1) * mp.power(mp.pi, -s / 2) * mp.gamma(s / 2) * mp.zeta(s)


def winding(R, M, dps):
    mp.mp.dps = dps
    args = []
    for k in range(M):
        th = 2 * mp.pi * k / M
        args.append(mp.arg(Xi(R * mp.exp(mp.mpc(0, 1) * th))))
    total = mp.mpf(0)
    for k in range(1, M):
        d = args[k] - args[k - 1]
        while d > mp.pi:
            d -= 2 * mp.pi
        while d < -mp.pi:
            d += 2 * mp.pi
        total += d
    d = args[0] - args[-1]
    while d > mp.pi:
        d -= 2 * mp.pi
    while d < -mp.pi:
        d += 2 * mp.pi
    total += d
    return total / (2 * mp.pi)


for R in (20, 30):
    expect = len([g for g in GAMMAS if g < R]) * 2
    print('R=%d  expected = %d' % (R, expect))
    for M in (128, 256, 512, 1024, 2048):
        w = winding(R, M, 18)
        print('   M=%4d  wind=' % M, mp.nstr(w, 8), ' err=%s' % mp.nstr(w - expect, 3))
    print()