# -*- coding: utf-8 -*-
"""诊断：omega_int 的求积是否可靠。对照 49n 的 omega_integral。"""
import math
import mpmath as mp

mp.mp.dps = 25
_logpi = math.log(math.pi)


def Omega(t):
    t = mp.mpf(t)
    return _logpi - mp.re(mp.digamma(mp.mpf(1) / 4 + mp.mpf(0.5) * 1j * t))


def ref(a):
    """直接 ∫_{-∞}^{∞} e^{-a t²} Ω dt / 2π，作为基准。"""
    def f(t):
        t = mp.mpf(t)
        return mp.e ** (-a * t * t) * Omega(t)
    return float(mp.quad(f, [-mp.inf, mp.inf]) / (2 * mp.pi))


def mine(a, m=0.0, half=14.0, nodes=None):
    sq = mp.sqrt(a)
    tot = mp.mpf(0)
    for sign in (1, -1):
        def f(s):
            s = mp.mpf(s)
            return mp.e ** (-s * s) * Omega(m + sign * s / sq)
        tot += mp.quad(f, [-mp.mpf(half), mp.mpf(half)])
    return float(tot / sq / (2 * mp.pi))


print('  a       ref(单峰)    mine(m=0)     mine/ref     half=20      half=30')
for a in (0.01, 0.001, 1e-4):
    r = ref(a)
    print('  %.0e  %10.6f  %10.6f  %10.6f  %10.6f  %10.6f'
          % (a, r, mine(a), mine(a) / r, mine(a, half=20), mine(a, half=30)))

print('\n单点直算 Ω：')
for t in (0, 2, 5, 10, 14.1347, 20, 50, 100, 300, 1000):
    print('  t=%8.4f  Ω=%10.6f' % (t, float(Omega(t))))