# -*- coding: utf-8 -*-
"""54c: 约束版 g 的零点侧 W 直算，与 pole-Omega 端对照"""
import json
import numpy as np
from scipy.signal import fftconvolve
from scipy.special import digamma

OUT = r'C:\proj2\_rh14_zeroside'
GAM = json.load(open(OUT + r'\_probe_47_gammas.json'))
gams = np.array([float(x) for x in GAM])
print('zeros:', len(gams), ' gamma_max =', gams.max())


def build(a, L=20.0, N=1 << 15):
    du = 2 * L / N
    u = (np.arange(N) - N // 2) * du
    w = np.where(np.abs(u) <= a, (1 - (u / a) ** 2) ** 2, 0.0)
    eu = np.exp(u / 2)
    M = [np.trapz(w * u ** k, dx=du) for k in range(3)]
    E = [np.trapz(w * u ** k * eu, dx=du) for k in range(3)]
    A = np.array([[M[0], M[1]], [E[0], E[1]]])
    b = np.array([-M[2], -E[2]])
    c0, c1 = np.linalg.solve(A, b)
    g = w * (c0 + c1 * u + u * u)
    return u, du, g


def ghat_complex(t, u, du, g):
    return np.trapz(g * np.exp(-1j * t * u), dx=du)


def omega(t):
    return np.log(np.pi) - np.real(digamma(0.25 + 0.5j * t))


rows = []
for av in [0.20, 0.25, 0.30, 0.346]:
    u, du, g = build(av)
    # pole / omega side
    h = fftconvolve(g, g, mode='same') * du
    pole = 2 * np.trapz(h * np.cosh(u / 2), dx=du)
    H = np.fft.fftshift(np.fft.fft(np.fft.ifftshift(h))) * du
    t = np.fft.fftshift(np.fft.fftfreq(len(h), d=du)) * 2 * np.pi
    H = np.real(H)
    m = np.abs(t) <= 60.0
    om = np.trapz(H[m] * omega(t[m]), t[m]) / (2 * np.pi)
    W_arch = pole - om
    # zero side
    s = 0.0
    for gk in gams:
        v = ghat_complex(gk, u, du, g)
        s += abs(v) ** 2
    print('a=%.3f  pole=%.3e  omega=%.3e  W_arch=%.6e  sum|ghat(gamma)|^2=%.6e  rel=%.2e'
          % (av, pole, om, W_arch, s, abs(s - W_arch) / abs(W_arch) if W_arch else 0))
    rows.append(dict(a=av, pole=float(pole), omega=float(om),
                     W_arch=float(W_arch), W_zero=float(s)))

json.dump(rows, open(OUT + r'\_probe_54c.json', 'w'), indent=1)
print('saved _probe_54c.json')