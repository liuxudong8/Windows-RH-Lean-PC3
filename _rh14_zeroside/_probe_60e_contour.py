# -*- coding: utf-8 -*-
"""60e: 52 号围道技术直接搬到 H_t 上。

Phi(u) = sum_n (2 pi^2 n^4 e^{9u/2} - 3 pi n^2 e^{5u/2}) exp(-pi n^2 e^{2u})
Xi(z) = 2 int_0^inf Phi(u) cos(zu) du
H_t(z) = 2 int_0^inf e^{t u^2} Phi(u) cos(zu) du

p_j(t) = -j R^{-2j} * (1/2pi) int_0^{2pi} log H_t(R e^{i th}) e^{-2 i j th} dth

先验证 t=0 时 p_j 能否回到 52 号那组值。
"""
import json
import os
import numpy as np
import mpmath as mp

mp.mp.dps = 45
BASE = r'C:\proj2\_rh14_zeroside'
pi = mp.pi
UMax = mp.mpf('2.5')


def Phi(u):
    s = mp.mpf(0)
    for n in range(1, 31):
        s += (2 * pi ** 2 * n ** 4 * mp.e ** (mp.mpf(9) / 2 * u)
              - 3 * pi * n ** 2 * mp.e ** (mp.mpf(5) / 2 * u)) \
             * mp.e ** (-pi * n ** 2 * mp.e ** (2 * u))
    return s


Xi0 = 2 * mp.quad(Phi, [0, UMax])
print('Xi(0)   =', mp.nstr(Xi0, 18))
print('expect  = 0.49712077818831411')
print('rel err = %.2e' % float(abs(Xi0 - mp.mpf('0.49712077818831411')) / mp.mpf('0.49712077818831411')))


def Ht(z, t):
    f = lambda u: mp.e ** (t * u ** 2) * Phi(u) * mp.cos(z * u)
    return 4 * mp.quad(f, [0, UMax])   # Xi(0) 校准：4 * int = xi(1/2+iz)


R = mp.mpf(12)
M = 64
t = mp.mpf(0)

print('\ncomputing %d contour values at R=%s ...' % (M, R))
vals = []
for k in range(M):
    th = 2 * pi * k / M
    z = R * mp.e ** (1j * th)
    vals.append(Ht(z, t))
print('done. |H| range: min %.3e  max %.3e'
      % (float(min(abs(v) for v in vals)), float(max(abs(v) for v in vals))))

# 复 log + 相位 unwrap
re = np.array([float(mp.re(mp.log(v))) for v in vals])
im = np.array([float(mp.im(mp.log(v))) for v in vals])
im = np.unwrap(im)
print('max |d(re)| within circle-scale: %.1e' % float(abs(re.max() - re.min())))
print('total phase drift / 2pi: %.4f' % (im[-1] / (2 * np.pi)))

# DFT: c_j = (1/M) sum_k (re+ i im) e^{-2 pi i j k / M}
def fourier(arr_re, arr_im, j):
    acc = 0j
    for k in range(M):
        ph = -2 * (2 * np.pi) * j * k / M
        acc += (arr_re[k] + 1j * arr_im[k]) * complex(np.cos(ph), np.sin(ph))
    return acc / M


print('\n  j     p_j(contour)          p_j(52 号)           rel diff')
REF = {1: '2.3104993115419e-2', 2: '3.717259928527e-5', 3: '1.4417393140097e-7',
       4: '6.6303168025299e-10', 5: '3.2136641506166e-12', 6: '1.587693451491e-14'}
out = {}
for j in range(1, 7):
    c = fourier(re, im, j)
    pj = -j * (mp.mpf(float(R)) ** (-2 * j)) * mp.mpf(str(c.real)) - 0j
    # 复数化
    pj_c = -mp.mpf(j) * (R ** (-2 * j)) * mp.mpc(c.real, c.imag)
    out[j] = pj_c
    ref = mp.mpf(REF[j])
    rel = float(abs(pj_c - ref) / abs(ref))
    print('  %2d  %22s  %22s  %.2e'
          % (j, mp.nstr(pj_c, 10), REF[j], rel))

json.dump({str(k): [float(mp.re(v)), float(mp.im(v))] for k, v in out.items()},
          open(os.path.join(BASE, '_probe_60e_p.json'), 'w'), indent=1)
print('\nsaved _probe_60e_p.json')