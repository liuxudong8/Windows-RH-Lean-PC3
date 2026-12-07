# -*- coding: utf-8 -*-
"""60j：mp 高精度重算 twist L(1)，并给 K = L*sqrt|D|"""
import numpy as np
import mpmath as mp

mp.mp.dps = 40
N = 61
NMAX = 20000


def sieve(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0].tolist()


primes = sieve(NMAX)


def a_p(p):
    x = np.arange(p, dtype=np.int64)
    d = (x * x + 4 * x ** 3 - 8 * x + 4) % p
    sq = np.zeros(p, dtype=bool)
    k = np.arange(1, p, dtype=np.int64)
    sq[(k * k) % p] = True
    chi = np.where(d == 0, 0, np.where(sq[d], 1, -1))
    return int(-chi.sum())


AP = {p: (-1 if p == N else a_p(p)) for p in primes}

an = [0] * (NMAX + 1)
an[1] = 1
for n in range(2, NMAX + 1):
    p = None
    for q in primes:
        if q * q > n:
            break
        if n % q == 0:
            p = q
            break
    if p is None:
        an[n] = AP[n]
    else:
        k = 0
        m = n
        while m % p == 0:
            m //= p
            k += 1
        vals = [1, AP[p]]
        for j in range(2, k + 1):
            vals.append(AP[p] * vals[j - 1] - p * vals[j - 2])
        an[n] = vals[k] * an[m]


def chi(n, D):
    if D == -3:
        r = n % 3
        return 0 if r == 0 else (1 if r == 1 else -1)
    if D == -4:
        return 0 if n % 2 == 0 else (1 if n % 4 == 1 else -1)


def L_right(D):
    Nd = N * D * D
    c = 1 / mp.sqrt(Nd)
    s = mp.mpf(0)
    for n in range(1, NMAX + 1):
        ch = chi(n, D)
        if ch:
            s += ch * an[n] * mp.exp(-2 * mp.pi * n * c) / n
    return 2 * s, c


L3, c3 = L_right(-3)
L4, c4 = L_right(-4)
print('L(E,-3,1) = %s   (c=%.8f)' % (mp.nstr(L3, 20), float(c3)))
print('L(E,-4,1) = %s   (c=%.8f)' % (mp.nstr(L4, 20), float(c4)))
print('ratio     = %s' % mp.nstr(L3 / L4, 16))
print('2/sqrt(3) = %s' % mp.nstr(2 / mp.sqrt(3), 16))
print()
K3 = L3 * mp.sqrt(3)
K4 = L4 * 2
print('K from -3 = %s' % mp.nstr(K3, 18))
print('K from -4 = %s' % mp.nstr(K4, 18))
print('差 = %s' % mp.nstr(K3 - K4, 6))
print()
print('4/sqrt(3) = %s   （上一轮的说法，差 %s）'
      % (mp.nstr(4 / mp.sqrt(3), 12), mp.nstr(abs(L3 - 4 / mp.sqrt(3)), 4)))
print()
# GZ 预测 ||f||^2，若 P_-3 = +-P
Lp = mp.mpf('0.485673651427')
hh = mp.mpf('0.079187731362')
nf2 = mp.sqrt(3) * Lp * L3 / (8 * mp.pi ** 2 * hh)
print('若 P_-3 = P 且 GZ 4.3 成立，则 ||f||^2 = %s' % mp.nstr(nf2, 12))