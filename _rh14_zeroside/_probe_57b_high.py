# -*- coding: utf-8 -*-
"""57b: how high can the t-contour go?  watch p_{j+1}/p_j -> y_1"""
import mpmath as mp
import numpy as np

mp.mp.dps = 40
M = 256
Y1 = 5.005244123618687e-3


def run(Rv):
    R = mp.mpf(Rv)
    re, im = [], []
    for k in range(M):
        th = 2 * mp.pi * k / M
        t = R * mp.exp(mp.mpc(0, 1) * th)
        s = mp.mpf('0.5') + mp.mpc(0, 1) * t
        z = mp.mpf('0.5') * s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)
        lg = mp.log(z)
        re.append(mp.re(lg))
        im.append(mp.im(lg))
    imu = [im[0]]
    for k in range(1, M):
        d = im[k] - im[k - 1]
        while d > mp.pi:
            d -= 2 * mp.pi
        while d < -mp.pi:
            d += 2 * mp.pi
        imu.append(imu[-1] + d)
    L = np.array([complex(float(a), float(b)) for a, b in zip(re, imu)])
    c = np.fft.fft(L) / M
    p = []
    for j in range(1, 61):
        p.append((-j * c[2 * j] / R ** (2 * j)).real)
    return p


for Rv in [10, 12]:
    p = run(Rv)
    print('\n=== R = %g ===' % Rv)
    print('   j        p_j            p_j/p_{j-1}    ratio/y1')
    for j in range(1, 51):
        if j == 1:
            print('  %2d  %.6e            -           -' % (j, p[j - 1]))
        else:
            r = p[j - 1] / p[j - 2]
            print('  %2d  %.6e   %.6e    %.3f' % (j, p[j - 1], r, r / Y1))
    print('  y_1 =', Y1)