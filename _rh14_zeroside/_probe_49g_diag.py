# -*- coding: utf-8 -*-
"""49g: 诊断素数和。三路独立算法互校：
  (A) 49f 的 SPF 递推
  (B) 暴力：逐个 n 试除分解，取最大 prome power 的 log p
  (C) 直接对 p^k <= nmax 枚举
"""
import math
import sympy

u0, sg, nmax = 4.0, 0.3, 601


def g(u):
    return math.exp(-(u - u0) ** 2 / (2.0 * sg * sg))


def lam_spf(nmax):
    lam = [0.0] * (nmax + 1)
    spf = list(range(nmax + 1))
    i = 2
    while i * i <= nmax:
        if spf[i] == i:
            for j in range(i * i, nmax + 1, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1
    bad = 0
    for n in range(2, nmax + 1):
        p = spf[n]
        m = n // p
        if m % p == 0:
            lam[n] = lam[m]
        else:
            lam[n] = math.log(p)
    return lam


A = lam_spf(nmax)
B = [0.0] * (nmax + 1)
for n in range(2, nmax + 1):
    f = sympy.factorint(n)
    if len(f) == 1:
        p = list(f.keys())[0]
        B[n] = math.log(p)

C = [0.0] * (nmax + 1)
for p in sympy.primerange(2, nmax + 1):
    pk = p
    while pk <= nmax:
        C[pk] = math.log(p)
        pk *= p

sA = sum(A[n] / math.sqrt(n) * g(math.log(n)) for n in range(2, nmax + 1))
sB = sum(B[n] / math.sqrt(n) * g(math.log(n)) for n in range(2, nmax + 1))
sC = sum(C[n] / math.sqrt(n) * g(math.log(n)) for n in range(2, nmax + 1))
print('A(spf)=%.6f  B(factorint)=%.6f  C(enumerate)=%.6f' % (sA, sB, sC))

mism = [(n, A[n], B[n]) for n in range(2, nmax + 1) if abs(A[n] - B[n]) > 1e-12]
print('A vs B 不一致个数:', len(mism))
for n, a, b in mism[:12]:
    print('   n=%d  A=%.6f  B=%.6f  factor=%s' % (n, a, b, sympy.factorint(n)))

print('\n贡献最大的 12 项：')
items = sorted(((C[n] / math.sqrt(n) * g(math.log(n)), n) for n in range(2, nmax + 1)),
               reverse=True)
for v, n in items[:12]:
    print('   n=%3d  value=%.6f  Lambda=%.4f' % (n, v, C[n]))