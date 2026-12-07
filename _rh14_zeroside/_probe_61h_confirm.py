# -*- coding: utf-8 -*-
"""61h：确认 X=-11/12 稳定（NMAX 变化），并确定 y 符号、ĥ(3P)"""
import numpy as np
import mpmath as mp

mp.mp.dps = 30
N = 61


def sieve(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0].tolist()


def make_an(NMAX):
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
    return an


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

print('NMAX      z                     X=wp(z)              x=X-1/12')
for NM in (4000, 8000, 12000, 16000):
    an = make_an(NM)
    z = mp.mpc(0)
    for n in range(1, NM + 1):
        if an[n]:
            z += an[n] * q ** n / n
    u = z * delta
    sn = mp.ellipfun('sn', u, k2)
    X = e3 + (e1 - e3) / sn ** 2
    print('%-9d %-21s %-20s %s'
          % (NM, mp.nstr(z, 12), mp.nstr(X, 14), mp.nstr(X - mp.mpf(1) / 12, 14)))

print()
print('3P 的验证：')
print('  P=(1,-1)；2P=(0,-1)（弦切）；3P=2P+P=(-1,2)')
print('  x=-1 对应 (-1,2) 或 (-1,-1)=-(3P)')
print()
print('若 P_-3 = 3P：')
print('  hhat(3P) = 9*0.079187731362 = %s' % mp.nstr(9 * mp.mpf('0.079187731362'), 12))
L3 = mp.mpf('2.3029474055305722152')
Lp = mp.mpf('0.485673651427')
nf2 = mp.sqrt(3) * Lp * L3 / (8 * mp.pi ** 2 * 9 * mp.mpf('0.079187731362'))
print('  由 GZ 反解 ||f||^2 = %s' % mp.nstr(nf2, 10))
print('  对照 60 号的预测 0.309842905502（基于 P_-3=P）')