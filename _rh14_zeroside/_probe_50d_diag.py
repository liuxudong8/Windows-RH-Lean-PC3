# -*- coding: utf-8 -*-
"""50d: 诊断——R(gamma0) 的残差随 N 截断与 GH 阶数是否收敛。"""
import math
import numpy as np
import numpy.polynomial.hermite as npH
from scipy.special import digamma
import mpmath as mp

mp.mp.dps = 30
OUT = r'C:\proj2\_rh14_zeroside'
sig = 0.30
SQ2 = math.sqrt(2.0)
LOGPI = math.log(math.pi)
TWO_PI = 2.0 * math.pi
G1 = 14.13472514173469379


def primes_upto(N):
    s = np.ones(N + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]


def lam_of(N):
    lam = np.zeros(N + 1)
    for p in primes_upto(N):
        L = math.log(float(p))
        pk = int(p)
        while pk <= N:
            lam[pk] = L
            pk *= int(p)
    return lam


def prime_sum(g0, N):
    lam = lam_of(N)
    n = np.arange(2, N + 1)
    ln = np.log(n.astype(float))
    la = lam[2:]
    k = la > 0
    w = (la[k] / np.sqrt(n[k])) * (2.0 * sig / math.sqrt(TWO_PI)) * np.exp(-0.5 * sig * sig * ln[k] * ln[k])
    return float(np.sum(w * np.cos(g0 * ln[k])))


def omega_gh(g0, deg):
    xs, ws = npH.hermgauss(deg)
    t = g0 + sig * SQ2 * xs
    om = LOGPI - np.real(digamma(0.25 + 0.5j * t))
    return float(sig * SQ2 * np.sum(ws * om) / TWO_PI)


def omega_mp(g0):
    def f(x):
        t = mp.mpf(g0) + sig * SQ2 * x
        return sig * SQ2 * (LOGPI - mp.re(mp.digamma(mp.mpf(1) / 4 + mp.mpf(0.5) * 1j * t)))
    return float(mp.quad(f, [-8, 0, 8]) / TWO_PI)


def pole_of(g0):
    return 2.0 * math.exp(-(g0 * g0 - 0.25) / (2.0 * sig * sig)) * math.cos(g0 / (2.0 * sig * sig))


print('--- omega: GH degree sweep at gamma0 = %.6f ---' % G1)
for d in (12, 20, 28, 40, 60, 80):
    print('  deg=%3d  omega = %.12f' % (d, omega_gh(G1, d)))
print('  mpmath     omega = %.12f' % omega_mp(G1))

print('\n--- prime/omega/N sweep at gamma0 = %.6f ---' % G1)
print('   %s %14s %14s %14s %12s' % ('N', 'prime', 'omega', 'R', 'R-1'))
for W in (10.0, 12.0, 14.0, 16.0):
    N = int(round(math.exp(W)))
    pr = prime_sum(G1, N)
    om = omega_gh(G1, 60)
    po = pole_of(G1)
    R = po - pr - om
    print('  e^%4.1f %14.8f %14.8f %14.8f %12.3e' % (W, pr, om, R, R - 1.0))

print('\n--- 低位点 gamma0 = 10.08（残差最大处） ---')
for W in (12.0, 14.0, 16.0):
    N = int(round(math.exp(W)))
    pr = prime_sum(10.08, N)
    om = omega_gh(10.08, 60)
    po = pole_of(10.08)
    R = po - pr - om
    print('  e^%4.1f  pole=% .3e prime=%14.8f omega=%14.8f  R=% .8f' % (W, po, pr, om, R))