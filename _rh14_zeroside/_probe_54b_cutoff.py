# -*- coding: utf-8 -*-
"""54b: 满足 hat g(0)=0, hat g(i/2)=0 的紧支撑 g，算 W = -Omega 项 (=pole 因 pole=0)。
g(u) = (1-(u/a)^2)^2 * (c0 + c1 u + c2 u^2), 解 c0,c1 使两个约束成立 (c2=1)。
"""
import numpy as np
from scipy.signal import fftconvolve
from scipy.special import digamma
import json

OUT = r'C:\proj2\_rh14_zeroside'


def moments(a, L=20.0, N=1 << 15):
    du = 2 * L / N
    u = (np.arange(N) - N // 2) * du
    w = np.where(np.abs(u) <= a, (1 - (u / a) ** 2) ** 2, 0.0)
    eu = np.exp(u / 2)
    M = [np.trapz(w * u ** k, dx=du) for k in range(3)]
    E = [np.trapz(w * u ** k * eu, dx=du) for k in range(3)]
    return u, du, w, M, E


def build_g(a, L=20.0, N=1 << 15):
    u, du, w, M, E = moments(a, L, N)
    # c2 = 1
    A = np.array([[M[0], M[1]], [E[0], E[1]]])
    b = np.array([-M[2], -E[2]])
    c0, c1 = np.linalg.solve(A, b)
    g = w * (c0 + c1 * u + u * u)
    return u, du, g


def omega(t):
    return np.log(np.pi) - np.real(digamma(0.25 + 0.5j * t))


def run(a, L=20.0, N=1 << 15, Tcut=60.0):
    u, du, g = build_g(a, L, N)
    # sanity: constraints
    c0 = np.trapz(g, dx=du)
    c1 = np.trapz(g * np.exp(u / 2), dx=du)
    h = fftconvolve(g, g, mode='same') * du
    pole = 2 * np.trapz(h * np.cosh(u / 2), dx=du)
    H = np.fft.fftshift(np.fft.fft(np.fft.ifftshift(h))) * du
    t = np.fft.fftshift(np.fft.fftfreq(len(h), d=du)) * 2 * np.pi
    H = np.real(H)
    m = np.abs(t) <= Tcut
    om = np.trapz(H[m] * omega(t[m]), t[m]) / (2 * np.pi)
    W = pole - om
    return dict(a=float(a), intg=float(c0), intgexp=float(c1),
                pole=float(pole), omega=float(om), W=float(W),
                dt=float(t[1] - t[0]))


print('constraint check: intg and int g e^{u/2} should both be ~0')
print('  a      int g      int g e^{u/2}   pole       Omega      W')
rows = []
for av in [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.346]:
    r = run(av)
    rows.append(r)
    print('  %.3f  %10.2e  %10.2e   %9.2e  %9.2e  %9.2e'
          % (r['a'], r['intg'], r['intgexp'], r['pole'], r['omega'], r['W']))

print('\nconvergence at a=0.346:')
for N in [1 << 13, 1 << 14, 1 << 15]:
    r = run(0.346, N=N)
    print('  N=%6d  dt=%.3f  W=%.6e' % (N, r['dt'], r['W']))
for L in [10.0, 20.0, 40.0]:
    r = run(0.346, L=L, N=1 << 16)
    print('  L=%5.1f  dt=%.3f  W=%.6e' % (L, r['dt'], r['W']))

json.dump(rows, open(OUT + r'\_probe_54b.json', 'w'), indent=1)
print('\nsaved _probe_54b.json')