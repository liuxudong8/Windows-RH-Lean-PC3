# -*- coding: utf-8 -*-
"""59b: arch 项改用 digamma 原积分重算，钉死公式。

Phi(s) = fhat_L(s-1)
LHS = 2 sum_{g>0} Re Phi(1/2+ig)
RHS = Phi(1) + Phi(0) - sum Lambda(n) g(n) - (1/2pi) int Phi(1/2+it) D(t) dt
D(t) = psi(1/4+it/2)+psi(1/4-it/2)-2log(pi)
"""
import json
import math
import numpy as np
from scipy.special import digamma

gammas = [float(x) for x in json.load(open(r'C:\proj2\_rh14_zeroside\_probe_47_gammas.json')) if float(x) > 0]


def sieve_lambda(nmax):
    lam = [0.0] * (nmax + 1)
    spf = list(range(nmax + 1))
    i = 2
    while i * i <= nmax:
        if spf[i] == i:
            for j in range(i * i, nmax + 1, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1
    for n in range(2, nmax + 1):
        p = spf[n]
        m = n // p
        if m % p == 0:
            lam[n] = lam[m]
        elif m == 1:
            lam[n] = math.log(p)
        else:
            lam[n] = 0.0
    return lam


def build_f(L, a, mu, npts=16384):
    half = L / 2.0
    u = np.linspace(-half + 1e-9, half - 1e-9, npts)
    w = np.exp(-1.0 / (1.0 - (u / half) ** 2))
    f = w * np.exp(-u * u / (2 * a * a)) * (1 + np.cos(mu * u)) * 0.5
    return u, f


def fhat(u, f, du, z):
    return np.sum(f * np.exp(z * u)) * du


def run(L, a, mu, tmax=40.0, nt=8000):
    u, f = build_f(L, a, mu)
    du = u[1] - u[0]
    ph1 = fhat(u, f, du, 0.0)
    ph0 = fhat(u, f, du, -1.0)
    lhs = 0.0
    for g in gammas:
        lhs += 2.0 * np.real(fhat(u, f, du, -0.5 + 1j * g))
    nmax = int(math.exp(L / 2.0)) + 2
    lam = sieve_lambda(nmax)
    pr = 0.0
    for n in range(2, nmax + 1):
        if lam[n]:
            pr += lam[n] * float(np.interp(math.log(n), u, f))
    t = np.linspace(-tmax, tmax, nt)
    D = np.real(digamma(0.25 + 0.5j * t) + digamma(0.25 - 0.5j * t)) - 2 * math.log(math.pi)
    ph = np.array([np.real(fhat(u, f, du, -0.5 + 1j * tt)) for tt in t])
    ar = float(np.trapezoid(ph * D, t)) / (2 * math.pi)
    rhs = ph1 + ph0 - pr - ar
    return dict(lhs=lhs, ph1=ph1, ph0=ph0, prime=pr, arch=ar, rhs=rhs,
                resid=lhs - rhs, rel=abs(lhs - rhs) / max(abs(lhs), 1e-30))


print('  L     a    mu        LHS         RHS        prime       arch       resid     rel')
for (L, a, mu) in ((10, 1.0, 14.1347), (10, 0.7, 14.1347), (12, 1.0, 14.1347),
                   (10, 1.0, 21.0220), (10, 1.0, 0.0), (10, 1.5, 14.1347),
                   (16, 1.2, 14.1347), (20, 1.5, 25.0109)):
    r = run(L, a, mu)
    print('%4.1f  %4.2f  %7.4f  %11.6f  %11.6f  %10.4f  %10.4f  %10.2e  %8.1e'
          % (L, a, mu, r['lhs'], r['rhs'], r['prime'], r['arch'], r['resid'], r['rel']))