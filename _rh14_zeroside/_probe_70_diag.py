# -*- coding: utf-8 -*-
"""70: 定位 H(gamma_k,0) ~ -5e-14 常数偏差的来源。"""
import numpy as np
import mpmath as mp

mp.mp.dps = 40
pi = mp.pi


def Phi(u):
    s = mp.mpf(0)
    for n in range(1, 31):
        s += (2 * pi ** 2 * n ** 4 * mp.e ** (mp.mpf(9) / 2 * u)
              - 3 * pi * n ** 2 * mp.e ** (mp.mpf(5) / 2 * u)) \
             * mp.e ** (-pi * n ** 2 * mp.e ** (2 * u))
    return s


def Xi(z):
    s = mp.mpf('0.5') + 1j * z
    v = mp.mpf('0.5') * s * (s - 1) * pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)
    return mp.re(v)


print('Phi(0) =', mp.nstr(Phi(mp.mpf(0)), 20))
print('Phi(0.5) =', mp.nstr(Phi(mp.mpf('0.5')), 12))
print('Phi(1.0) =', mp.nstr(Phi(mp.mpf(1)), 6))
print('Phi(1.5) =', mp.nstr(Phi(mp.mpf('1.5')), 6))

print('\n-- 总质量 --')
I_tot = mp.quad(lambda u: Phi(u), [0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.5])
print('quad  int Phi =', mp.nstr(I_tot, 20), ' 4x =', mp.nstr(4 * I_tot, 20))
print('Xi(0)          =', mp.nstr(Xi(mp.mpf(0)), 20))
print('Xi(0)/4        =', mp.nstr(Xi(mp.mpf(0)) / 4, 20))

print('\n-- 逐点 H(gamma_k, 0) 用 mp.quad --')
for gs in ['14.134725141734693790', '21.022039638771554993', '30.424876125859513210',
           '49.773832477672302182']:
    z = mp.mpf(gs)
    v = 4 * mp.quad(lambda u: Phi(u) * mp.cos(z * u),
                    [0, 0.15, 0.3, 0.45, 0.6, 0.8, 1.0, 1.25, 1.5])
    print('  z=%-22s H_quad=%-24s Xi(z)=%s'
          % (gs, mp.nstr(v, 12), mp.nstr(Xi(z), 8)))

print('\n-- GL 不同节点数对比 z=21.022 --')
z = mp.mpf('21.022039638771554993')
for NG in (400, 800, 1200, 2400):
    xn, wn = np.polynomial.legendre.leggauss(NG)
    U = [mp.mpf('0.75') * (mp.mpf(str(x)) + 1) for x in xn]
    W = [mp.mpf('0.75') * mp.mpf(str(w)) for w in wn]
    v = 4 * sum(W[i] * Phi(U[i]) * mp.cos(z * U[i]) for i in range(NG))
    print('  NG=%-5d H=%.6e' % (NG, float(v)))