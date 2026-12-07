# -*- coding: utf-8 -*-
"""Hecke 参数空间模型：GL(2) vs GL(1) 的 theta_p 支撑"""
import math
import json

# ---------- 数点算 a_p（43a1: y^2+y=x^3+x^2）----------
def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(2, n + 1) if s[i]]

def legendre(a, p):
    r = pow(a % p, (p - 1) // 2, p)
    return 0 if r == 0 else (1 if r == 1 else -1)

def ap_43(p):
    if p == 2:
        return -2
    if p == 43:
        return -1
    s = 0
    for x in range(p):
        s += legendre(4 * x ** 3 + 4 * x ** 2 + 1, p)
    return -s

NMAX = 3000
ps = primes_upto(NMAX)

data = []
for p in ps:
    a = ap_43(p)
    s = a / (2 * math.sqrt(p))
    if s > 1: s = 1.0
    if s < -1: s = -1.0
    th = math.acos(s)
    data.append((p, a, s, th))

# 验证已知值
known = {2: -2, 3: -2, 5: -4, 7: 0, 11: 3, 13: -5, 17: -3, 19: -2, 43: -1}
d = {p: a for p, a, _, _ in data}
print("verify a_p:", all(d.get(p) == v for p, v in known.items()))
for p in sorted(known):
    print("  p=%d  a=%d  expect=%d  %s" % (p, d.get(p, 999), known[p], "OK" if d.get(p) == known[p] else "FAIL"))

# ---------- 43a1 的 theta 分布 ----------
ths = [t for _, _, _, t in data if _ != 43]
n = len(ths)
# Sato-Tate 半圆律：(2/pi) sin^2(theta)
bins = 20
h = [0] * bins
for t in ths:
    b = min(int(t / math.pi * bins), bins - 1)
    h[b] += 1
print("\n43a1: n =", n)
print("mean |a_p|/2sqrt(p) =", sum(abs(s) for _, _, s, _ in data if _ != 43) / n)
print("expect (Sato-Tate) 2/pi =", 2 / math.pi)
print("theta mean =", sum(ths) / n, "  (uniform expect pi/2 =", math.pi / 2, ")")

# 离散化熵（把 theta 落在多少个 bin 里）
occ = sum(1 for c in h if c > 0)
print("occupied bins of %d = %d" % (bins, occ))

# ---------- GL(1) 对照 ----------
# zeta: a_p = 1 固定，theta = 0，支撑 = 单点
# chi_-3: a_p = chi(p) in {+1,-1}, 界 1 => theta in {0, pi}
chi3 = {}
for p in ps:
    if p == 3:
        chi3[p] = 0
    else:
        r = p % 3
        chi3[p] = 1 if r == 1 else -1
occ_chi = len(set(chi3[p] for p in ps if chi3[p] != 0))
print("\nGL(1) zeta: 支撑点数 = 1  (theta == 0)")
print("GL(1) chi-3: 支撑点数 =", occ_chi, " (theta in {0, pi})")

# ---------- 导出绘图数据 ----------
out = {
    "theta": [t for _, _, _, t in data if _ != 43],
    "hist": h,
    "bins": bins,
    "n": n,
}
with open(r"C:\proj2\_rh14_zeroside\_hecke_theta.json", "w") as f:
    json.dump(out, f)
print("\nsaved json")