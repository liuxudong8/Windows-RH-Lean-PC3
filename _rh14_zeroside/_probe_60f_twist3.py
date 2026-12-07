# -*- coding: utf-8 -*-
"""60f：twist L 值 X=1280 终极判别（numpy 加速 a_p）"""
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
print('素数个数', len(primes))


def a_p(p):
    x = np.arange(p, dtype=np.int64)
    d = (x * x + 4 * x ** 3 - 8 * x + 4) % p
    sq = np.zeros(p, dtype=bool)
    k = np.arange(1, p, dtype=np.int64)
    sq[(k * k) % p] = True
    chi = np.where(d == 0, 0, np.where(sq[d], 1, -1))
    return int(-chi.sum())


AP = {}
for p in primes:
    AP[p] = -1 if p == N else a_p(p)
print('a_p 完成 %.1f s' % (time.time() - t0))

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


def chi3_arr():
    r = ns % 3
    return np.where(r == 0, 0, np.where(r == 1, 1, -1))


def chi4_arr():
    r = ns % 2
    r4 = ns % 4
    return np.where(r == 0, 0, np.where(r4 == 1, 1, -1))


c3 = chi3_arr()
c4 = chi4_arr()


def Ltwist_np(chi, X):
    w = chi * an_np * np.exp(-ns / X) / ns
    return mp.mpf(w.sum())


print()
print('  X      L(-3,1)                L(-4,1)            dL(-3) vs 上一点')
prev3 = None
for X in (320, 640, 1280):
    v3 = Ltwist_np(c3, X)
    v4 = Ltwist_np(c4, X)
    d = '' if prev3 is None else mp.nstr(v3 - prev3, 3)
    print('%5d  %-22s %-18s %s' % (X, mp.nstr(v3, 14), mp.nstr(v4, 14), d))
    prev3 = v3

print()
print('2/ sqrt(3) =', mp.nstr(2 / mp.sqrt(3), 12))
print('4/sqrt(3)  =', mp.nstr(4 / mp.sqrt(3), 12))
print('耗时 %.1f s' % (time.time() - t0))