# -*- coding: utf-8 -*-
"""54: Connes cutoff 下的 W_inf —— numpy/FFT 版"""
import numpy as np
from scipy.special import digamma
import json

OUT = r'C:\proj2\_rh14_zeroside'


def build(a, N=1 << 14):
    """g on [-a,a]: (1-(u/a)^2)^2 ; h = g*g on [-2a,2a]"""
    L = 2 * a
    du = 2 * L / N
    u = (np.arange(N) - N // 2) * du          # u in [-L, L)
    gg = np.where(np.abs(u) <= a, (1 - (u / a) ** 2) ** 2, 0.0)
    h = np.convolve(gg, gg)[N // 2: N // 2 + N] * du   # centered conv
    return u, du, h


def omega(t):
    return np.log(np.pi) - np.real(digamma(0.25 + 0.5j * t))


def compute(a, N=1 << 14, Tcut=400.0):
    u, du, h = build(a, N)
    L = 2 * a
    # pole = 2 * int h cosh(u/2) du
    pole = 2.0 * np.trapz(h * np.cosh(u / 2), dx=du)
    # hhat via FFT
    H = np.fft.fftshift(np.fft.fft(np.fft.ifftshift(h))) * du
    t = np.fft.fftshift(np.fft.fftfreq(len(h), d=du)) * 2 * np.pi
    H = np.real(H)                      # h is even real -> hhat real even
    m = np.abs(t) <= Tcut
    om = np.trapz(H[m] * omega(t[m]), t[m]) / (2 * np.pi)
    prime = 0.0
    W = pole - prime - om
    # h(0) = ||g||_2^2
    h0 = np.trapz(h, dx=du)
    return dict(a=float(a), pole=float(pole), omega=float(om),
                prime=0.0, W=float(W), ratio=float(W / pole),
                h0=float(h0), tmax=float(np.abs(t).max()))


print('log2 =', np.log(2))
rows = []
for av in [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.33, 0.346]:
    r = compute(av)
    rows.append(r)
    print('a=%.3f  pole=%.6e  Omega=%.6e  W=%.6e  W/pole=%.3e  tmax=%.0f'
          % (r['a'], r['pole'], r['omega'], r['W'], r['ratio'], r['tmax']))

# convergence check on a=0.33
print('\nconvergence (a=0.33):')
for N in [1 << 12, 1 << 13, 1 << 14, 1 << 15]:
    r = compute(0.33, N=N)
    print('  N=%6d  W=%.8e  W/pole=%.4e' % (N, r['W'], r['ratio']))

json.dump(rows, open(OUT + r'\_probe_54.json', 'w'), indent=1)
print('\nsaved _probe_54.json')