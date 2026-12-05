# -*- coding: utf-8 -*-
"""复核 39 号 §7 的额外行/额外核度数失配，用可行参数 k=8,m=4,t=17。"""
from fractions import Fraction as F

k, m, t = 8, 4, 17
u = [F(55, 2), F(45, 2), F(35, 2), F(25, 2), F(15, 2), F(5, 2), F(-5, 2), F(-15, 2)]
v = [F(25), F(20), F(15), F(10), F(5), F(0), F(-5)]
b = [F(8), F(28), F(48), F(68)]
e = [F(18), F(38), F(58), F(78)]
w = F(100)
def N(j): return k + j * (t + 1)
nV = k + m - 1 + t

def sigPar(i):
    if i < k - 1: return v[i]
    if i - (k - 1) < m: return -b[i - (k - 1)]
    return F(0)

def aPlus(j, i):
    return sigPar(i) + w - F(nV - 1 - 2 * i, 2) - F((k + j - 1) - (m - j), 2)

def srcPar(i):
    if i < k:
        if 1 <= i and i + 1 < k: return v[i - 1] - F(1, 2)
        return u[i]
    ell = (i - k) // (t + 1)
    if ell >= m: return F(0)
    r = (i - k) % (t + 1) + 1
    return -e[ell] + F(t + 2 - 2 * r, 2)

def nu(j, i):
    return srcPar(i) + w - F(N(j - 1) + N(j) - 1 - 2 * i, 2)

print("nV =", nV)
for j in (1, 2, 3):
    nplus = k + j - 1
    bad = [(i, aPlus(j, i), nu(j, i + 1)) for i in range(nplus - 1) if aPlus(j, i) < nu(j, i + 1)]
    print("j=%d 行数=%d 违反数=%d %s" % (j, nplus, len(bad), bad))
print("\n源稿只要求 1<=i<k，即 0 基 i=0..%d；上表只在 i>=k 处失配" % (k - 2))
print("b_0 下界：-b_0 < u_8 = %s  => b_0 >= %d" % (u[-1], int(-u[-1]) + 1))
print("\n第 9 行 / 第 10 列（j=2）：R_9 = %s, nu_10 = %s" % (aPlus(2, 8), nu(2, 9)))