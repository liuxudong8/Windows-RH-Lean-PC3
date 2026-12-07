# -*- coding: utf-8 -*-
"""58d: 用零点侧做真值，定 pole 项对"高斯组合"的正确形式。

f = c1*g(u-u1) + c2*g(u-u2), g=exp(-u^2/(2s^2))
零点侧 = sum_gamma |fhat(gamma)|^2
右侧 = pole - prime - arch
候选 pole:
  A: 2*pi*s^2*exp(s^2/4) * (c1+c2)^2
  B: 2*pi*s^2*exp(s^2/4) * |c1*e^{i u1/2} + c2*e^{i u2/2}|^2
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


def run(sg, u1, u2, c1, c2):
    umax = max(u1, u2)
    nmax = int(math.exp(umax + 10 * sg)) + 2
    lam = sieve_lambda(nmax)
    # zero side
    zs = 0.0
    for gg in gammas:
        a = c1 * math.exp(-sg * sg * gg * gg / 2.0) * math.cos(u1 * gg)
        b = c1 * math.exp(-sg * sg * gg * gg / 2.0) * math.sin(u1 * gg)
        a2 = c2 * math.exp(-sg * sg * gg * gg / 2.0) * math.cos(u2 * gg)
        b2 = c2 * math.exp(-sg * sg * gg * gg / 2.0) * math.sin(u2 * gg)
        re, im = a + a2, -(b + b2)
        zs += (re * re + im * im) * (2 * math.pi * sg * sg)
    # h = f * ftilde
    cen = u1 - u1, u1 - u2, u2 - u1, u2 - u2
    wt = c1 * c1, c1 * c2, c2 * c1, c2 * c2
    A = sg * math.sqrt(math.pi)

    def hval(u):
        s = 0.0
        for w, cc in zip(wt, cen):
            s += w * A * math.exp(-(u - cc) ** 2 / (4 * sg * sg))
        return s

    pr = 0.0
    for n in range(2, nmax + 1):
        if lam[n]:
            pr += lam[n] / math.sqrt(n) * hval(math.log(n))
    L = umax + 14 * sg
    u = np.linspace(-L, L, 600001)
    u = np.where(np.abs(u) < 1e-9, 1e-9, u)
    kk = np.exp(-u / 2.0) / np.expm1(2.0 * u) - 1.0 / (2.0 * u)
    hh = np.zeros_like(u)
    for w, cc in zip(wt, cen):
        hh += w * A * np.exp(-(u - cc) ** 2 / (4 * sg * sg))
    ar = float(np.trapezoid(hh * kk, u))

    base = 2 * math.pi * sg * sg * math.exp(sg * sg / 4.0)
    poleA = base * (c1 + c2) ** 2
    poleB = base * abs(c1 * complex(math.cos(u1 / 2), math.sin(u1 / 2))
                       + c2 * complex(math.cos(u2 / 2), math.sin(u2 / 2))) ** 2
    return dict(zero=zs, prime=pr, arch=ar, poleA=poleA, poleB=poleB,
                rA=poleA - pr - ar, rB=poleB - pr - ar)


print(' sg  u1   u2   c1   c2        zero          A:resid      B:resid')
print('--- 注意 pole 的量级 ---')
for sg in (0.07, 0.10, 0.20, 0.35, 0.50):
    print('  sigma=%.2f  pole=%.4e   fhat(gamma1)=%.4e'
          % (sg, 2 * math.pi * sg * sg * math.exp(sg * sg / 4.0),
             sg * math.sqrt(2 * math.pi) * math.exp(-sg * sg * 14.1347 ** 2 / 2.0)))
print()
for sg in (0.4, 0.6):
    for (u1, u2, c1, c2) in ((5.0, 5.0, 1.0, 0.0), (5.0, 5.0, 1.0, 1.0),
                             (4.0, 6.0, 1.0, 1.0), (4.0, 6.0, 1.0, -1.0),
                             (3.0, 7.0, 1.0, 0.5)):
        r = run(sg, u1, u2, c1, c2)
        print('%.1f %4.1f %4.1f %4.1f %4.1f  %12.4e  %11.3e  %11.3e'
              % (sg, u1, u2, c1, c2, r['zero'], r['zero'] - r['rA'], r['zero'] - r['rB']))