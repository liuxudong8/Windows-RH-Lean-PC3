# -*- coding: utf-8 -*-
"""60d：twisted L 值 L(E,-3,1) 与 L(E,-4,1)，检验 Waldspurger 比例"""
import mpmath as mp

mp.mp.dps = 30
N = 61
NMAX = 4200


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
    s = 0
    for x in range(p):
        d = (x * x + 4 * x ** 3 - 8 * x + 4) % p
        if d:
            s += 1 if pow(d, (p - 1) // 2, p) == 1 else -1
    return -s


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


def kronecker_neg3(n):
    r = n % 3
    if r == 0:
        return 0
    return 1 if r == 1 else -1


def kronecker_neg4(n):
    if n % 2 == 0:
        return 0
    return 1 if n % 4 == 1 else -1


def Ltwist(chi, X, NM):
    tot = mp.mpf(0)
    for n in range(1, NM + 1):
        if an[n] == 0:
            continue
        c = chi(n)
        if c == 0:
            continue
        tot += mp.mpf(c * an[n]) / n * mp.e ** (-mp.mpf(n) / X)
    return tot


print('L(E,-3,1) 的 X 扫描（NM=20X）:')
r3 = []
for X in (40, 80, 160):
    NM = 20 * X
    if NM > NMAX:
        break
    v = Ltwist(kronecker_neg3, X, NM)
    r3.append((X, v))
    print('  X=%3d  %s' % (X, mp.nstr(v, 12)))

print()
print('L(E,-4,1) 的 X 扫描:')
r4 = []
for X in (40, 80, 160):
    NM = 20 * X
    if NM > NMAX:
        break
    v = Ltwist(kronecker_neg4, X, NM)
    r4.append((X, v))
    print('  X=%3d  %s' % (X, mp.nstr(v, 12)))


def extrap(rows):
    if len(rows) < 3:
        return rows[-1][1]
    (X1, d1), (X2, d2), (X3, d3) = rows[-3], rows[-2], rows[-1]
    u1, u2, u3 = mp.mpf(1) / X1, mp.mpf(1) / X2, mp.mpf(1) / X3
    # 二次拟合 c + k*u + m*u^2
    A = mp.matrix([[1, u1, u1 ** 2], [1, u2, u2 ** 2], [1, u3, u3 ** 2]])
    b = mp.matrix([d1, d2, d3])
    sol = mp.lu_solve(A, b)
    return sol[0]


v3 = extrap(r3)
v4 = extrap(r4)
print()
print('外推 L(E,-3,1) =', mp.nstr(v3, 12))
print('外推 L(E,-4,1) =', mp.nstr(v4, 12))
print()
print('比值 L(-3)/L(-4) =', mp.nstr(v3 / v4, 10))
print('若 c_3^2 = c_4^2 = 1，Waldspurger 要求比值 = sqrt(3)/sqrt(4) =', mp.nstr(mp.sqrt(3) / 2, 10))
print()
print('K = L(-3)*sqrt(3) =', mp.nstr(v3 * mp.sqrt(3), 10))
print('K = L(-4)*sqrt(4) =', mp.nstr(v4 * 2, 10))