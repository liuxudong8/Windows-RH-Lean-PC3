# -*- coding: utf-8 -*-
"""61b：尺度扫描。x(c)=wp(c z)，找使 x=1 的 c；同时报 x(c) 的形状"""
import numpy as np
import mpmath as mp

mp.mp.dps = 30
N = 61
NMAX = 8000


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
    return int(-np.where(d == 0, 0, np.where(sq[d], 1, -1)).sum())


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

g2 = mp.mpf(97) / 12
g3 = mp.mpf(-1009) / 216
roots = mp.polyroots([mp.mpf(4), 0, -g2, -g3], maxsteps=200, extraprec=100)
e1 = [r.real for r in roots if abs(r.imag) < mp.mpf('1e-18')][0]
e2 = [r for r in roots if r.imag > 0][0]
e3 = mp.conj(e2)
delta = mp.sqrt(e1 - e3)
k2 = (e2 - e3) / (e1 - e3)

tauH = mp.mpc(-27, mp.sqrt(3)) / 122
q = mp.e ** (2j * mp.pi * tauH)
z = mp.mpc(0)
for n in range(1, NMAX + 1):
    if an[n]:
        z += an[n] * q ** n / n


def xof(c):
    u = c * z * delta
    sn = mp.ellipfun('sn', u, k2)
    return e3 + (e1 - e3) / sn ** 2


print('c        x(c)                 |x-1|')
cs = [0.02, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 1.0, 1.5, 2.0]
for c in cs:
    v = xof(mp.mpf(c))
    print('%-8.3f %-22s %.3e' % (c, mp.nstr(v, 10), float(abs(v - 1))))

print()
print('z = %s' % mp.nstr(z, 10))
print('delta = %s   k2 = %s' % (mp.nstr(delta, 8), mp.nstr(k2, 8)))
print()
print('omega1 = 6.13319314839; z/(omega1) = %s' % mp.nstr(z / mp.mpf('6.13319314839'), 8))
print('若 c 的合理值 = 2*pi/omega1 * 6.133... 之类，观察 c 与这些量的比')