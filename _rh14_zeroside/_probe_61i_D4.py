# -*- coding: utf-8 -*-
"""61i：D=-4 的 Heegner 点，检验是否也落在 x=-1"""
import numpy as np
import mpmath as mp

mp.mp.dps = 30
N = 61
NMAX = 12000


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


def heegner_x(a, b, disc_abs):
    """tau=(-b + i sqrt(|D|))/(2a)"""
    tau = mp.mpc(-b, mp.sqrt(disc_abs)) / (2 * a)
    q = mp.e ** (2j * mp.pi * tau)
    z = mp.mpc(0)
    for n in range(1, NMAX + 1):
        if an[n]:
            z += an[n] * q ** n / n
    u = z * delta
    sn = mp.ellipfun('sn', u, k2)
    X = e3 + (e1 - e3) / sn ** 2
    return tau, q, z, X


for D, a, b in ((-3, 61, 27), (-4, 61, 22)):
    tau, q, z, X = heegner_x(a, b, -D)
    x = X - mp.mpf(1) / 12
    print('D=%d  tau=%s' % (D, mp.nstr(tau, 10)))
    print('   |q|=%.8f   z=%s' % (float(abs(q)), mp.nstr(z, 10)))
    print('   X=%s   x=X-1/12=%s' % (mp.nstr(X, 14), mp.nstr(x, 14)))
    print()

print('对照：x=-1 -> ±3P（3P=(-1,2)）；x=1 -> ±P（P=(1,-1)）')