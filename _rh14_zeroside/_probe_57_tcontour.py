# -*- coding: utf-8 -*-
"""57: t-plane contour for p_j.  Xi(t) = xi(1/2+it), analytic radius 14.13."""
import mpmath as mp
import numpy as np

mp.mp.dps = 40
R = mp.mpf(10)
M = 256

REF = [2.3104993115419e-2, 3.717259928527e-5, 1.4417393140097e-7,
       6.6303168025299e-10, 3.2136641506166e-12, 1.587693451491e-14,
       7.9033257240467e-17, 3.9464713999988e-19, 1.973265e-21,
       9.872165e-24, 4.940256e-26, 2.472494e-28]


def Xi(t):
    s = mp.mpf('0.5') + mp.mpc(0, 1) * t
    return mp.mpf('0.5') * s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)


re = []
im = []
for k in range(M):
    th = 2 * mp.pi * k / M
    t = R * mp.exp(mp.mpc(0, 1) * th)
    z = Xi(t)
    re.append(mp.re(mp.log(z)))
    im.append(mp.im(mp.log(z)))
    if k % 64 == 0:
        print('  sampled', k, '/', M, flush=True)

# unwrap imaginary part
imu = [im[0]]
for k in range(1, M):
    d = im[k] - im[k - 1]
    while d > mp.pi:
        d -= 2 * mp.pi
    while d < -mp.pi:
        d += 2 * mp.pi
    imu.append(imu[-1] + d)
print('phase winding over circle =', float(imu[-1] - imu[0]), '(should be ~0)')

L = np.array([complex(float(a), float(b)) for a, b in zip(re, imu)])
c = np.fft.fft(L) / M

print('\n  j     p_j (contour)        p_j (ref, Taylor)     rel.diff')
for j in range(1, 11):
    pj = -j * c[2 * j] / R ** (2 * j)
    ref = REF[j - 1]
    rd = abs(pj.real - ref) / abs(ref)
    print('  %2d  %+.6e %+.2ej   %.6e   %.2e'
          % (j, pj.real, pj.imag, ref, rd))