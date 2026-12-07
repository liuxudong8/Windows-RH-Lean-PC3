# -*- coding: utf-8 -*-
"""60b：用 Abel 极限 + 数值微分求 61a1 的 L'(1)，不依赖 Fricke 符号"""
import mpmath as mp

mp.mp.dps = 25
N = 61
NMAX = 2400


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
        if d == 0:
            continue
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

print('前 11 个 a_n:', [an[i] for i in range(1, 12)])


def L_abel(s, X, NM):
    """sum a_n n^{-s} e^{-n/X}"""
    tot = mp.mpf(0)
    for n in range(1, NM + 1):
        if an[n] == 0:
            continue
        tot += mp.mpf(an[n]) * mp.power(n, -s) * mp.e ** (-mp.mpf(n) / X)
    return tot


X = 100
NM = 2000
print()
print('L(1) 用 Abel 求和（应 ~0）:')
for XX in (50, 100, 200):
    print('  X=%3d  L(1) = %s' % (XX, mp.nstr(L_abel(1, XX, min(20 * XX, NMAX)), 6)))

print()
print("L'(1) 数值微分：")
for h in (1e-2, 3e-3, 1e-3, 3e-4):
    vp = L_abel(1 + h, X, NM)
    vm = L_abel(1 - h, X, NM)
    d = (vp - vm) / (2 * h)
    print('  h=%.0e   L(1+h)=%s  L(1-h)=%s  L\'=%s'
          % (h, mp.nstr(vp, 6), mp.nstr(vm, 6), mp.nstr(d, 10)))

print()
print('文献 L\'(1) = 0.485673651427')