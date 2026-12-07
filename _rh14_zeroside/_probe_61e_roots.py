# -*- coding: utf-8 -*-
"""61e：解 x(c)=1,0,-1 的 c，检验是否为简单有理数"""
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
    u = mp.mpf(c) * z * delta
    sn = mp.ellipfun('sn', u, k2)
    return e3 + (e1 - e3) / sn ** 2


for tgt in (1, 0, -1, 2):
    print('目标 x = %d' % tgt)
    for c0 in (1, 2, 5, 11, 14, 20, 27, 30, 40, 60):
        try:
            r = mp.findroot(lambda c: xof(c) - tgt, mp.mpf(c0), tol=mp.mpf('1e-25'))
            xr = xof(r)
            print('   c0=%-3d -> c = %s   (x=%s, 残差 %s)'
                  % (c0, mp.nstr(r, 14), mp.nstr(xr, 10), mp.nstr(abs(xr - tgt), 3)))
        except Exception:
            pass
    print()

print('参考：c 若为 27 → 核=27；若为 61/2 → 30.5；若为 3/2 → 1.5')
print('z=%s  z/(omega1)=%s' % (mp.nstr(z, 10), mp.nstr(z / mp.mpf('6.13319314839'), 8)))