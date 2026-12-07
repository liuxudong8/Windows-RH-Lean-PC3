# -*- coding: utf-8 -*-
"""59a: C^inf 紧支撑 f 的显式公式验证（先把公式钉死，再谈惯性）。

f(u) = w(u)*exp(-u^2/(2a^2))*(1+cos(mu*u))/2,  w: [0,L] 的 C^inf 窗（偶延拓）
Phi(s) = int_0^inf g(x) x^{s-1} dx = fhat_L(s-1),  fhat_L(z)=int f(u)e^{zu}du
LHS = 2*sum_{gamma>0} Re fhat_L(-1/2+i gamma)
RHS = fhat_L(0) + fhat_L(-1) - sum_n Lambda(n) h(log n) - PV int h(u) e^{-u/2}/(e^{2u}-1) du
h = f * f (f even)
"""
import json
import math
import numpy as np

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


def build_f(L, a, mu, npts=8192):
    half = L / 2.0
    u = np.linspace(-half, half, npts)
    w = np.exp(-1.0 / (1.0 - (u / half) ** 2))
    f = w * np.exp(-u * u / (2 * a * a)) * (1 + np.cos(mu * u)) * 0.5
    return u, f


def fhat_L(u, f, du, z):
    return np.sum(f * np.exp(z * u)) * du


def run(L, a, mu):
    u, f = build_f(L, a, mu)
    du = u[1] - u[0]
    ph0 = fhat_L(u, f, du, 0.0)
    ph1 = fhat_L(u, f, du, -1.0)
    lhs = 0.0
    for g in gammas:
        lhs += 2.0 * np.real(fhat_L(u, f, du, -0.5 + 1j * g))
    # h = f * f
    conv = np.convolve(f, f[::-1]) * du
    uh = np.linspace(-(len(conv) - 1) * du / 2, (len(conv) - 1) * du / 2, len(conv))
    nmax = int(math.exp(L / 2 * 0.9)) + 2
    lam = sieve_lambda(nmax)
    pr = 0.0
    for n in range(2, nmax + 1):
        if lam[n]:
            pr += lam[n] / math.sqrt(n) * float(np.interp(math.log(n), uh, conv))
    uu = uh.copy()
    uu[np.abs(uu) < 1e-12] = 1e-12
    kk = np.exp(-uu / 2.0) / np.expm1(2.0 * uu) - 1.0 / (2.0 * uu)
    ar = float(np.trapezoid(conv * kk, uh))
    rhs = ph0 + ph1 - pr - ar
    return dict(L=L, a=a, mu=mu, ph0=ph0, ph1=ph1, lhs=lhs, prime=pr, arch=ar,
                rhs=rhs, resid=lhs - rhs,
                rel=abs(lhs - rhs) / max(abs(lhs), 1e-30))


print('  L     a    mu      LHS         RHS         resid       rel')
for (L, a, mu) in ((10, 1.0, 14.1347), (10, 0.7, 14.1347), (12, 1.0, 14.1347),
                   (10, 1.0, 21.0220), (10, 1.0, 0.0), (16, 1.2, 14.1347)):
    r = run(L, a, mu)
    print('%4.1f  %4.2f  %7.4f  %11.6f  %11.6f  %10.2e  %9.2e'
          % (r['L'], r['a'], r['mu'], r['lhs'], r['rhs'], r['resid'], r['rel']))