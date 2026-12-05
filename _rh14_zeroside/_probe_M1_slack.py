# -*- coding: utf-8 -*-
"""最小解处 (III.69)(III.70) 的余量：看尺寸侧在哪一点最紧。"""
import math
from fractions import Fraction as F

k, m, t = 8, 4, 17

def h(x):
    return 0.0 if x <= 0 else x * math.log(x) - x

def logfact(n):
    return math.lgamma(n + 1)

def zeta(j):
    return F(k + (2 * j - 1) * (t + 1), 2)

print("k=%d m=%d t=%d" % (k, m, t))
print("j :  delta    (III.69) 余量      (III.70) 余量")
for W in (F(10), F(20)):
    print("\n--- W = %s ---" % W)
    for j in range(1, m + 1):
        d = (j - 1) * t
        # 最小解：nu_i = W 全等，R_i = W + delta 全等
        # (III.69): sum_{i>=2} h(nu_i) - log H(A+) <=  h(nu_1) + B La
        # 已知 log H >= (k-1) log((W+d)!)，故余量 = (k-1)[log((W+d)!) - h(W)]
        slack69 = (k - 1) * (logfact(int(W + d)) - h(float(W)))
        # (III.70): sum nu_i - k w - a* <= k(zeta+Delta) + w + B
        # 最小解 sum nu = k W = k(w - zeta)，故 LHS = -k zeta - a*，几乎恒成立
        # 取 a* = 0、Delta = 0、忽略 B，余量 = k*zeta + w + k*zeta 量级
        slack70 = float(k * zeta(j) + (zeta(j) + W) + k * zeta(j))
        print("j=%d  delta=%-3d   %10.3f          %10.1f" % (j, d, slack69, slack70))

print("\n对照：j=1、delta=0 时 R_i = nu_{i+1} 取等，(III.69) 只剩 Stirling 项")
for W in (10, 20, 50):
    print("  W=%2d : (k-1)[log(W!)-h(W)] = %.3f ;  (k-1)*0.5*log(2*pi*W) = %.3f"
          % (W, (k - 1) * (logfact(W) - h(W)), (k - 1) * 0.5 * math.log(2 * math.pi * W)))