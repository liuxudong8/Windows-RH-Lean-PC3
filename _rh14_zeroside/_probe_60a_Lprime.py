# -*- coding: utf-8 -*-
"""60a：61a1 的 L'(1) 独立重建（修正版：Legendre 计数 + 正确乘性扩展）"""
import mpmath as mp

mp.mp.dps = 30
N = 61
NMAX = 400


def sieve(n):
    s = [True] * (n + 1)
    s[0] = s[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            for j in range(i * i, n + 1, i):
                s[j] = False
    return [i for i in range(2, n + 1) if s[i]]


primes = sieve(NMAX)


def a_p_fast(p):
    """E: y^2+xy=x^3-2x+1, a_p = -sum_x chi(x^2+4x^3-8x+4)"""
    s = 0
    for x in range(p):
        d = (x * x + 4 * x ** 3 - 8 * x + 4) % p
        if d == 0:
            continue
        s += 1 if pow(d, (p - 1) // 2, p) == 1 else -1
    return -s


AP = {}
for p in primes:
    AP[p] = -1 if p == N else a_p_fast(p)

print('a_p:', {p: AP[p] for p in primes if p <= 23})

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

print('前 11 个 a_n（应 1,-1,-2,-1,-3,2,1,3,1,3,-5）：')
print([an[i] for i in range(1, 12)])


def J(T):
    T = mp.mpf(T)
    if T < mp.mpf('1e-10'):
        return T * mp.log(T) - T
    return mp.quad(lambda u: mp.e ** (-u) * mp.log(u), [0, 1, T])


c = 1 / mp.sqrt(N)
Lp = mp.mpf(0)
for n in range(1, NMAX + 1):
    if an[n] == 0:
        continue
    Tn = 2 * mp.pi * n * c
    eT = mp.e ** (-Tn)
    term = 2 * J(Tn) + (1 - eT) * (mp.log(N) - 2 * mp.log(2 * mp.pi * n))
    Lp += mp.mpf(an[n]) / n * term

print()
print("L'(61a1,1) =", mp.nstr(Lp, 15))
print('文献值     = 0.485673651427')