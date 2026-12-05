# -*- coding: utf-8 -*-
"""49c: 直接测 Gamma 项该等于什么。
hhat(t)=exp(-a t^2), h(u)=(4 pi a)^{-1/2} exp(-u^2/(4a))。
取 a 小到大，打印实测 arch 与各候选形式的比值。
"""
import json
import math
import numpy as np
import mpmath as mp

mp.mp.dps = 30

with open('_probe_47_gammas.json', 'r', encoding='utf-8') as f:
    gammas = [float(g) for g in json.load(f) if float(g) > 0]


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
        lam[n] = lam[m] if m % p == 0 else math.log(p)
    return lam


def zero_sum(a):
    return 2.0 * sum(math.exp(-a * g * g) for g in gammas)


def prime_sum(a, lam, nmax):
    s = 0.0
    for n in range(2, nmax + 1):
        if lam[n]:
            u = math.log(n)
            s += lam[n] / math.sqrt(n) * 2.0 * math.exp(-u * u / (4 * a)) / math.sqrt(4 * math.pi * a)
    return s


def cand(a, kind):
    def f(r):
        r = mp.mpf(r)
        om = mp.re(mp.digamma(mp.mpf(1) / 4 + mp.mpf(0.5) * 1j * r))
        w = mp.e ** (-a * r * r)
        if kind == '2Re':
            return w * 2 * om
        if kind == 'Re':
            return w * om
        if kind == '2Re_minus_2logpi':
            return w * (2 * om - 2 * mp.log(mp.pi))
        if kind == '2Re_plus_2logpi':
            return w * (2 * om + 2 * mp.log(mp.pi))
        raise ValueError(kind)
    return float(mp.quad(f, [-mp.inf, mp.inf]) / (2 * mp.pi))


print('a      umax    nmax     pole        prime       zero        A_measured')
print('-' * 96)
rows = []
for a in (0.40, 0.20, 0.10, 0.05, 0.02, 0.01):
    umax = math.sqrt(90.0 * a)
    nmax = int(math.exp(umax)) + 2
    lam = sieve_lambda(nmax)
    pole = 2.0 * math.exp(a / 4.0)
    pr = prime_sum(a, lam, nmax)
    zs = zero_sum(a)
    A = pole - pr - zs
    print('%-5.2f  %6.2f  %7d  %10.5f  %10.3e  %10.5f  %12.5f'
          % (a, umax, nmax, pole, pr, zs, A))
    rows.append({'a': a, 'pole': pole, 'prime': pr, 'zero': zs, 'A': A})

print('\n常数候选与 A 的比值（A 是多少倍）')
print('-' * 96)
print('a      C(2Re)      A/C(2Re)   C(Re)       A/C(Re)    C(2Re-2logpi)  A/that')
for r in rows:
    a = r['a']
    c2 = cand(a, '2Re')
    c1 = cand(a, 'Re')
    c3 = cand(a, '2Re_minus_2logpi')
    print('%-5.2f  %11.5f  %9.4f  %10.5f  %9.4f  %13.5f  %8.4f'
          % (a, c2, r['A'] / c2, c1, r['A'] / c1, c3, r['A'] / c3))
    r.update({'C_2Re': c2, 'C_Re': c1, 'C_2Re_minus_2logpi': c3})

json.dump(rows, open('_probe_49c.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('\nsaved _probe_49c.json')