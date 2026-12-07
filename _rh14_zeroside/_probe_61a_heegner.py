# -*- coding: utf-8 -*-
"""61a：Heegner 点下降。tau=(-27+i sqrt3)/122 (D=-3, 61|a)，z=sum a_n q^n/n，x=wp(z)"""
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

# ---------- 1. tau_E ----------
jE = mp.mpf(-912673) / 61
cs = [196884, 21493760, 864299970, 20245856256, 333202640600, 4252023300096]


def jfun(tau):
    q = mp.e ** (2j * mp.pi * tau)
    s = 1 / q + 744
    for i, c in enumerate(cs, 1):
        s += c * q ** i
    return s


def f(tau):
    return jfun(tau) - jE


tauE = mp.findroot(f, mp.mpc(0.5, 1.54))
print('tau_E = %s' % mp.nstr(tauE, 12))
print('  j(tau_E) - j_E = %s' % mp.nstr(f(tauE), 3))
# 若 Re 不在 [-0.5,0.5]，做模变换
if tauE.real > mp.mpf('0.5'):
    tauE = tauE - 1
    print('  平移后 tau_E = %s' % mp.nstr(tauE, 12))
if tauE.real < mp.mpf('-0.5'):
    tauE = tauE + 1
    print('  平移后 tau_E = %s' % mp.nstr(tauE, 12))

# ---------- 2. e_i ----------
g2 = mp.mpf(97) / 12
g3 = mp.mpf(-1009) / 216
roots = mp.polyroots([mp.mpf(4), 0, -g2, -g3], maxsteps=200, extraprec=100)
real = [r.real for r in roots if abs(r.imag) < mp.mpf('1e-18')]
e1 = real[0]
comp = [r for r in roots if r.imag > 0]
e2 = comp[0]
e3 = mp.conj(e2)
print('e1=%s  e2=%s  e3=%s' % (mp.nstr(e1, 12), mp.nstr(e2, 12), mp.nstr(e3, 12)))
print('  e1+e2+e3 = %s (应0),  e1e2+e2e3+e3e1 = %s (应 %s)'
      % (mp.nstr(e1 + e2 + e3, 6), mp.nstr(e1 * e2 + e2 * e3 + e3 * e1, 10), mp.nstr(-g2, 10)))

# ---------- 3. z at Heegner tau ----------
tauH = mp.mpc(-27, mp.sqrt(3)) / 122
q = mp.e ** (2j * mp.pi * tauH)
print()
print('tau_H = %s' % mp.nstr(tauH, 12))
print('|q| = %s' % mp.nstr(abs(q), 10))

z = mp.mpc(0)
for n in range(1, NMAX + 1):
    if an[n]:
        z += an[n] * q ** n / n
print('z = %s   |z|=%s' % (mp.nstr(z, 12), mp.nstr(abs(z), 8)))
print('z/omega1 = %s' % mp.nstr(z / mp.mpf('6.13319314839'), 10))

# ---------- 4. wp ----------
delta = mp.sqrt(e1 - e3)
k2 = (e2 - e3) / (e1 - e3)
u = z * delta
sn = mp.ellipfun('sn', u, k2)
x = e3 + (e1 - e3) / sn ** 2
print()
print('u = %s' % mp.nstr(u, 12))
print('sn = %s' % mp.nstr(sn, 12))
print('x = wp(z) = %s' % mp.nstr(x, 14))
print('y^2+xy=x^3-2x+1 的残差 = %s' % mp.nstr(x ** 3 - 2 * x + 1, 10))
print()
print('目标：x 应为 1（对应 (1,-1) 或 (1,0)）')