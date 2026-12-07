# -*- coding: utf-8 -*-
"""60f: 决定性核对——H_t 的数值积分在实/复点上是否等于 xi(1/2+iz)。"""
import mpmath as mp

mp.mp.dps = 40
pi = mp.pi
UMax = mp.mpf('2.5')


def Phi(u):
    s = mp.mpf(0)
    for n in range(1, 31):
        s += (2 * pi ** 2 * n ** 4 * mp.e ** (mp.mpf(9) / 2 * u)
              - 3 * pi * n ** 2 * mp.e ** (mp.mpf(5) / 2 * u)) \
             * mp.e ** (-pi * n ** 2 * mp.e ** (2 * u))
    return s


def Ht(z, t, fac=2):
    f = lambda u: mp.e ** (t * u ** 2) * Phi(u) * mp.cos(z * u)
    return fac * mp.quad(f, [0, UMax])


def xi_via_zeta(z):
    s = mp.mpf('0.5') + 1j * z
    return s * (s - 1) / 2 * pi ** (-s / 2) * mp.gamma(s / 2) * (mp.zeta(s))


print('   z       H_t(2*int)          xi(1/2+iz)           rel diff')
for zv in [0, 3, 6, 9, 12]:
    z = mp.mpf(zv)
    h = Ht(z, mp.mpf(0))
    x = xi_via_zeta(z)
    print('%5.1f  %20s  %20s  %.2e'
          % (zv, mp.nstr(h, 12), mp.nstr(x, 12), float(abs(h - x) / abs(x))))

print('\ncomplex point z = 12*exp(i*pi/4):')
z = 12 * mp.e ** (1j * pi / 4)
h = Ht(z, mp.mpf(0))
x = xi_via_zeta(z)
print('H_t  =', mp.nstr(h, 12))
print('xi   =', mp.nstr(x, 12))
print('rel  = %.2e' % float(abs(h - x) / abs(x)))