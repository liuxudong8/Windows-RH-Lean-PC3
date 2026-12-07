# -*- coding: utf-8 -*-
"""50c: 分辨率—截断权衡。sigma=0.4, 取更大的 N，只看间距 1.77 的那一对
(48.00515, 49.77383)，验证能否分开；同时报告同 N 下 sigma=0.6 的残差对比。"""
import math

import numpy as np
import numpy.polynomial.hermite as npH
from scipy.special import digamma
import json

OUT = r'C:\proj2\_rh14_zeroside'
SQ2 = math.sqrt(2.0)
LOGPI = math.log(math.pi)
TWO_PI = 2.0 * math.pi
ZA, ZB = 48.00515, 49.77383


def primes_upto(N):
    s = np.ones(N + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]


def setup(NMAX):
    lam = np.zeros(NMAX + 1)
    for p in primes_upto(NMAX):
        L = math.log(float(p))
        pk = int(p)
        while pk <= NMAX:
            lam[pk] = L
            pk *= int(p)
    n = np.arange(2, NMAX + 1)
    la = lam[2:]
    k = la > 0
    return n[k].astype(float), la[k]


def run(sig, NMAX, g0s):
    nn, ll = setup(NMAX)
    logn = np.log(nn)
    w = (ll / np.sqrt(nn)) * (2.0 * sig / math.sqrt(TWO_PI)) * np.exp(-0.5 * sig * sig * logn * logn)
    prime = np.cos(np.outer(g0s, logn)) @ w
    xs, ws = npH.hermgauss(40)
    omega = np.array([float(sig * SQ2 * np.sum(
        ws * (LOGPI - np.real(digamma(0.25 + 0.5j * (x + sig * SQ2 * xs)))))) / TWO_PI for x in g0s])
    pole = np.array([2.0 * math.exp(-(x * x - 0.25) / (2 * sig * sig)) * math.cos(x / (2 * sig * sig)) for x in g0s])
    return pole - prime - omega


gams = np.array([float(x) for x in json.load(open(OUT + r'\_probe_47_gammas.json', encoding='utf-8'))])

print('sigma   N        max|R-ref|   R(48.005)  R(49.774)  R(48.889)  peak-gap resolved?')
for sig, W in ((0.6, 11.0), (0.4, 16.0), (0.35, 18.0)):
    N = int(round(math.exp(W)))
    g0s = np.arange(47.0, 51.0, 0.002)
    R = run(sig, N, g0s)
    ref = np.zeros_like(g0s)
    for g in gams[(gams > 47) & (gams < 51)]:
        ref += np.exp(-(g - g0s) ** 2 / (2 * sig * sig)) + np.exp(-(g + g0s) ** 2 / (2 * sig * sig))
    dev = np.max(np.abs(R - ref))
    ra, rb, rm = (float(np.interp(x, g0s, R)) for x in (ZA, ZB, 0.5 * (ZA + ZB)))
    # 判据：中点值应明显低于两峰（分离），否则是平台
    sep = 'NO (platform)' if rm > 0.9 * min(ra, rb) else 'YES'
    print('%.2f   e^%-4.0f  %.3e   %9.6f  %9.6f  %9.6f  %s' % (sig, W, dev, ra, rb, rm, sep))
    if sig == 0.4:
        np.save(OUT + r'\_probe_50c_R.npy', np.vstack([g0s, R, ref]))