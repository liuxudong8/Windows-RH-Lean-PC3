# -*- coding: utf-8 -*-
"""60g：twist L(1) 用 Mellin 右半段 = 2*sum chi(n)a_n/n*exp(-2pi n c), c=1/sqrt(N|D|^2)"""
import time
import numpy as np
import mpmath as mp

mp.mp.dps = 30
N = 61
NMAX = 26000
t0 = time.time()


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

an_np = np.array(an[1:], dtype=float)
ns = np.arange(1, NMAX + 1)


def chi3():
    r = ns % 3
    return np.where(r == 0, 0, np.where(r == 1, 1, -1))


def chi4():
    return np.where(ns % 2 == 0, 0, np.where(ns % 4 == 1, 1, -1))


def L_right(chi, D):
    Nd = N * D * D
    c = 1.0 / np.sqrt(Nd)
    w = chi * an_np / ns * np.exp(-2 * np.pi * ns * c)
    return 2 * mp.mpf(w.sum()), c


for nm, chi, D in (('L(E,-3,1)', chi3(), 3), ('L(E,-4,1)', chi4(), 4)):
    v, c = L_right(chi, D)
    print('%s  c=%.6f  value = %s' % (nm, c, mp.nstr(v, 14)))

print()
print('4/sqrt(3) =', mp.nstr(4 / mp.sqrt(3), 12))
print('2         = 2')
print('A=1 时若 L = Omega/sqrt(D)*A，则 Omega(-3) = %s, Omega(-4) = %s'
      % ('?', '?'))
print('耗时 %.1f s' % (time.time() - t0))