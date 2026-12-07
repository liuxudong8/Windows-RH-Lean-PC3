# -*- coding: utf-8 -*-
"""60c：L'(1) 的 X 扫描外推 + Omega+ 独立积分"""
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

print('a_n 前 11:', [an[i] for i in range(1, 12)])


def L_abel(s, X, NM):
    tot = mp.mpf(0)
    for n in range(1, NM + 1):
        if an[n]:
            tot += mp.mpf(an[n]) * mp.power(n, -s) * mp.e ** (-mp.mpf(n) / X)
    return tot


h = mp.mpf('1e-3')
print()
print("L'(1) 的 X 扫描（NM = 20X）：")
rows = []
for X in (40, 80, 160, 320):
    NM = min(20 * X, NMAX)
    if NM < 20 * X:
        continue
    vp = L_abel(1 + h, X, NM)
    vm = L_abel(1 - h, X, NM)
    d = (vp - vm) / (2 * h)
    rows.append((X, d))
    print('  X=%3d  L\'=%s   L(1)=%s' % (X, mp.nstr(d, 10), mp.nstr(L_abel(1, X, NM), 4)))

if len(rows) >= 2:
    (X1, d1), (X2, d2) = rows[-2], rows[-1]
    # 假设 d(X) = c + k/X，外推
    k = (d2 - d1) / (1 / X2 - 1 / X1)
    c = d2 - k / X2
    print('  外推 X->inf:  %s' % mp.nstr(c, 12))

print()
print('--- Omega+ ---')
coef = [4, 1, -8, 4]  # 4x^3 + x^2 - 8x + 4


def f(x):
    return 4 * x ** 3 + x ** 2 - 8 * x + 4


e1 = mp.findroot(f, -1.5)
print('实根 e1 =', mp.nstr(e1, 20))
print('验证 f(e1) =', mp.nstr(f(e1), 5))


def integrand(t):
    x = e1 + t * t
    return 2 * t / mp.sqrt(f(x))


om = 2 * mp.quad(integrand, [0, 0.5, 2, 10, mp.inf])
print('Omega+ = 2*int_{e1}^inf dx/sqrt(f) =', mp.nstr(om, 12))
print("文献 Omega+ * h = L'(1) = 0.485673651427, h = 0.079187731362")
print('则 Omega+ 应为', mp.nstr(mp.mpf('0.485673651427') / mp.mpf('0.079187731362'), 12))