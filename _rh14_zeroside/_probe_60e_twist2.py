# -*- coding: utf-8 -*-
"""60e：twisted L 值，X 加大到 320，确认 K = 3*pi*||f||^2/||g||^2"""
import time
import mpmath as mp

mp.mp.dps = 30
N = 61
NMAX = 6600

t0 = time.time()


def sieve(n):
    s = [True] * (n + 1)
    s[0] = s[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            for j in range(i * i, n + 1, i):
                s[j] = False
    return [i for i in range(2, n + 1) if s[i]]


primes = sieve(NMAX)


def a_p(p):
    sq = bytearray(p)
    for k in range(1, p):
        sq[(k * k) % p] = 1
    s = 0
    for x in range(p):
        d = (x * x + 4 * x ** 3 - 8 * x + 4) % p
        if d:
            s += 1 if sq[d] else -1
    return -s


AP = {p: (-1 if p == N else a_p(p)) for p in primes}
print('a_p 计算完成 %.1f s' % (time.time() - t0))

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


def chi3(n):
    r = n % 3
    return 0 if r == 0 else (1 if r == 1 else -1)


def chi4(n):
    if n % 2 == 0:
        return 0
    return 1 if n % 4 == 1 else -1


def Ltwist(chi, X, NM):
    tot = mp.mpf(0)
    for n in range(1, NM + 1):
        if an[n] == 0:
            continue
        c = chi(n)
        if c:
            tot += mp.mpf(c * an[n]) / n * mp.e ** (-mp.mpf(n) / X)
    return tot


r3, r4 = [], []
print()
print('  X     L(-3,1)                L(-4,1)')
for X in (40, 80, 160, 320):
    NM = 20 * X
    v3 = Ltwist(chi3, X, NM)
    v4 = Ltwist(chi4, X, NM)
    r3.append((X, v3))
    r4.append((X, v4))
    print('%4d  %-22s %s' % (X, mp.nstr(v3, 12), mp.nstr(v4, 12)))


def extrap2(rows):
    (X1, d1), (X2, d2), (X3, d3) = rows[-3], rows[-2], rows[-1]
    u1, u2, u3 = mp.mpf(1) / X1, mp.mpf(1) / X2, mp.mpf(1) / X3
    A = mp.matrix([[1, u1, u1 ** 2], [1, u2, u2 ** 2], [1, u3, u3 ** 2]])
    sol = mp.lu_solve(A, mp.matrix([d1, d2, d3]))
    return sol[0]


def extrap1(rows):
    (X1, d1), (X2, d2) = rows[-2], rows[-1]
    k = (d2 - d1) / (mp.mpf(1) / X2 - mp.mpf(1) / X1)
    return d2 - k / X2


print()
for name, rows in (('L(-3)', r3), ('L(-4)', r4)):
    print('%s: 1/X 外推 %s    1/X^2 外推 %s'
          % (name, mp.nstr(extrap1(rows), 12), mp.nstr(extrap2(rows), 12)))

print()
print('4/sqrt(3) =', mp.nstr(4 / mp.sqrt(3), 12))
print('4/2       = 2')
print('耗时 %.1f s' % (time.time() - t0))