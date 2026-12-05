# -*- coding: utf-8 -*-
"""逐字实现 Lean Numbers.lean 的 uW/srcPar/aPlus/aMinus/nu，检验行序与块结构。
参数取满足 Params.lean Ranks + HCParam 全部约束的一组。"""
from fractions import Fraction as F

k, m, t = 6, 4, 15          # m+3<=k, m even, k+m-1+5<=t, 3m<t
def N(j): return k + j * (t + 1)

# HCParam
u = [F(55, 2), F(45, 2), F(35, 2), F(25, 2), F(15, 2), F(5, 2)]
v = [F(25), F(20), F(15), F(10), F(5)]
b = [F(0), F(18), F(36), F(54)]
e = [F(9), F(27), F(45), F(63)]
w = F(100)

def check_params():
    ok = all(v[i] < u[i] and u[i+1] < v[i] for i in range(k-1))
    ok &= (-b[0] < u[k-1])
    ok &= all(e[j] - b[j] >= F(t+3, 2) for j in range(m))
    ok &= all(b[j+1] - e[j] >= F(t+3, 2) for j in range(m-1))
    ok &= all(x.denominator == 2 for x in u) and all(x.denominator == 1 for x in v+b+e)
    return ok

def uW(i, delta=frozenset()):
    if 1 <= i and i + 1 < k:
        return v[i-1] - F(1, 2) - (F(1) if (i-1) in delta else F(0))
    return u[i]

def sigPar(i):
    if i < k - 1: return v[i]
    if i - (k-1) < m: return -b[i-(k-1)]
    return F(0)

def srcPar(i, delta):
    if i < k: return uW(i, delta)
    ell = (i-k)//(t+1)
    if ell >= m: return F(0)
    r = (i-k) % (t+1) + 1
    return -e[ell] + F(t+2-2*r, 2)

nV = k + m - 1 + t
def aPlus(j, i):
    return sigPar(i) + w - F(nV-1-2*i, 2) - F((k+j-1) - (m-j), 2)
def aMinus(j, c):
    bb = b[j+c] if j+c < m else F(0)
    return bb - w - F(t+1+2*c, 2)
def nu(j, i, delta=frozenset()):
    return srcPar(i, delta) + w - F(N(j-1)+N(j)-1-2*i, 2)

print("params ok:", check_params(), " k,m,t =", k, m, t, " nV =", nV)
print("\n[1] i<k 段：uW 与源稿 u 的差（delta=空）")
print("  i :   uW(i)    u[i]    paper_u[i+1]?  差uW-u")
for i in range(k):
    print("  %d : %8s %8s %10s %10s" % (i, uW(i), u[i], u[i] if i < k else '-', uW(i)-u[i]))

print("\n[2] nu 的 i<k 段是否严格递减")
seq = [nu(1, i) for i in range(k)]
print("  ", [str(x) for x in seq], " 严格递减:", all(seq[i] > seq[i+1] for i in range(k-1)))

print("\n[3] 行序 R_i >= nu_{i+1} (j=1, sigW=(k, m-1))")
for j in (1, 2, 3):
    nplus = k + j - 1
    bad = []
    for i in range(0, min(nplus, N(j-1)-1)):
        if aPlus(j, i) < nu(j, i+1):
            bad.append((i, aPlus(j, i), nu(j, i+1)))
    print("  j=%d  行数=%d  违反数=%d %s" % (j, nplus, len(bad), bad[:3] if bad else ""))

print("\n[4] i>=k 段的块结构（j=3, N(2)=%d）" % N(2))
j = 3
n = N(j-1)
rows = [(i, nu(j, i)) for i in range(k, n)]
for ell in range(m):
    seg = [(i, x) for (i, x) in rows if (i-k)//(t+1) == ell]
    if not seg: continue
    vals = {x for _, x in seg}
    print("  block %d  i=%d..%d  列数=%d  取值=%s  预测块高=%s" % (
        ell, seg[0][0], seg[-1][0], len(seg), "{"+",".join(str(x) for x in sorted(vals))+"}",
        -e[ell] + w - F(N(j-1)+N(j), 2) + k + F(t+3, 2) + ell*(t+1) - 1))
print("  块间落差(实测 / 预测 (t+1)-(e[ell+1]-e[ell])):")
for ell in range(m-1):
    lo, hi = k+ell*(t+1), k+(ell+1)*(t+1)
    if hi >= n: break
    print("    %d->%d : %s / %s" % (ell, ell+1, nu(j, hi)-nu(j, lo), (t+1)-(e[ell+1]-e[ell])))

print("\n[5] delta 的作用（j=2，delta={0}）")
for i in range(k):
    print("  i=%d  nu=%s  nu(delta)={%s}  差=%s" % (i, nu(2, i), str(nu(2, i, frozenset({0}))), nu(2, i, frozenset({0}))-nu(2, i)))

print("\n[6] aMinus 的 c 段（j=1, m-j=%d 列）" % (m-1))
print("  ", [str(aMinus(1, c)) for c in range(m-1)])