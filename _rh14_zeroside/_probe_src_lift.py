# -*- coding: utf-8 -*-
"""按 Lean Numbers.lean:211/216/224 逐字实现 uW / srcPar / nu，检验 i>=k 的 lift 算术。"""
from fractions import Fraction as F

k, m, t = 6, 2, 13


def N(j):
    return k + j * (t + 1)


e = [F(-7), F(-3), F(1), F(4)]
b = [F(0)] * m


def srcPar(i):
    if i < k:
        return F(0)
    ell = (i - k) // (t + 1)
    if ell >= m:
        return F(0)
    r = (i - k) % (t + 1) + 1
    return -e[ell] + F(t + 2 - 2 * r, 2)


def nu(j, eQ, i):
    return srcPar(i) + eQ - F(N(j - 1) + N(j) - 1 - 2 * i, 2)


j, eQ = 3, F(20)
n = N(j - 1)
print("k=%d m=%d t=%d j=%d eQ=%s  n=N(%d)=%d" % (k, m, t, j, eQ, j - 1, n))
print(" i :  sigma(r)      nu(i)     plateau_pred")
for i in range(k, n):
    ell = (i - k) // (t + 1)
    r = (i - k) % (t + 1) + 1
    sig = F(t + 2 - 2 * r, 2)
    P = -e[ell] + eQ - F(N(j - 1) + N(j), 2) + k + F(t + 3, 2) + ell * (t + 1) - 1
    print("%2d : %9s  %9s  %9s  %s" % (i, sig, nu(j, eQ, i), P, "OK" if nu(j, eQ, i) == P else "MISMATCH"))

print("\n--- 块内是否等高、块间落差 = (t+1)-(e[ell+1]-e[ell]) ---")
for ell in range(m - 1):
    lo = k + ell * (t + 1)
    hi = lo + t + 1
    vals = {nu(j, eQ, i) for i in range(lo, hi)}
    step = nu(j, eQ, hi) - nu(j, eQ, lo)
    print("block %d : 取值集合 %s  实测落差=%s  预测=%s" % (
        ell, "{" + ", ".join(str(v) for v in sorted(vals)) + "}", step, (t + 1) - (e[ell + 1] - e[ell])))

print("\n--- sigma 的 t+1 个值之和 ---")
print("sum =", sum(F(t + 2 - 2 * r, 2) for r in range(1, t + 2)), " (应为 0)")

print("\n--- nu 线性部分总和 = -N(j-1)*N(j)/2 ? ---")
for jj in range(1, 6):
    s = sum(-F(N(jj - 1) + N(jj) - 1 - 2 * i, 2) for i in range(N(jj - 1)))
    print("j=%d  sum=%s  pred=%s  %s" % (jj, s, -F(N(jj - 1) * N(jj), 2),
                                         "OK" if s == -F(N(jj - 1) * N(jj), 2) else "MISMATCH"))


def uW(i):
    if 1 <= i and i + 1 < k:
        return F(-1, 2)
    return F(0)


def nu_abs(jj, eQ):
    tot = F(0)
    for i in range(N(jj - 1)):
        sp = uW(i) if i < k else srcPar(i)
        tot += sp + eQ - F(N(jj - 1) + N(jj) - 1 - 2 * i, 2)
    return tot


print("\n--- nuAbs 随 j（v_i=0, delta=0, 仅看 j-依赖） ---")
prev = None
for jj in range(1, 6):
    v = nu_abs(jj, eQ)
    print("j=%d nuAbs=%s   差=%s" % (jj, v, "" if prev is None else v - prev))
    prev = v