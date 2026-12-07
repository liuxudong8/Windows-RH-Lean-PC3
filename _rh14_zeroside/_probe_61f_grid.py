# -*- coding: utf-8 -*-
"""61f：细网格扫 c，找 |x-1| 最小处"""
import numpy as np
import mpmath as mp

mp.mp.dps = 25
N = 61
NMAX = 6000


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
        if p == N:
            vals = [1] + [AP[p] ** j for j in range(1, k + 1)]
        else:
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


cs = np.arange(0.4, 40.0, 0.005)
best = []
for cv in cs:
    v = xof(mp.mpf(cv))
    d = abs(v - 1)
    best.append((float(d), float(cv), v))

best.sort(key=lambda t: t[0])
print('|x-1| 最小的十个 c：')
for d, c, v in best[:10]:
    print('  c=%.4f   |x-1|=%.3e   x=%s' % (c, d, mp.nstr(v, 10)))

print()
print('x 实部/虚部在 c=1,2,27 处：')
for c in (1, 2, 27):
    v = xof(mp.mpf(c))
    print('  c=%d  x=%s' % (c, mp.nstr(v, 12)))