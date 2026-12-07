# -*- coding: utf-8 -*-
"""75：Toeplitz/指标路线的成本阶——单次缠绕数需要多少位精度"""
import mpmath as mp

GAMMAS = [14.134725141734693, 21.022039638771555, 25.010857580145688,
          30.424876125859513, 32.935061587739190, 37.586178158825671]


def Xi(z):
    s = mp.mpf(1) / 2 + mp.mpc(0, 1) * z
    return mp.mpf(1) / 2 * s * (s - 1) * mp.power(mp.pi, -s / 2) * mp.gamma(s / 2) * mp.zeta(s)


def winding(R, M, dps):
    mp.mp.dps = dps + 10          # 工作精度略高于判定位数
    prev = None
    total = mp.mpf(0)
    for k in range(M):
        th = 2 * mp.pi * k / M
        z = R * mp.exp(mp.mpc(0, 1) * th)
        v = Xi(z)
        if prev is not None:
            total += mp.arg(v / prev)
        prev = v
    return total / (2 * mp.pi)


for R in (20, 30):
    expect = len([g for g in GAMMAS if g < R]) * 2      # ±gamma 各一个
    print('R=%d  expected winding = %d' % (R, expect))
    for dps in (3, 4, 5, 6, 7, 8, 10, 12, 15, 20):
        w = winding(R, 256, dps)
        print('   dps=%2d  wind=%s' % (dps, mp.nstr(w, 6)))
    print('   0.34*R = %.2f' % (0.3407 * R))
    print()