# -*- coding: utf-8 -*-
"""最小正斜率间隙：枚举所有散布 = s 的非增整数斜率向量，求间隙的极值与构型唯一性。"""
import itertools
import math
from fractions import Fraction as F

k = 8

def gaps_for_spread(s, k):
    """x 非增整数，x_1 - x_k = s，x_1 = s（归一化），枚举中间 k-2 个。"""
    out = []
    for mid in itertools.combinations_with_replacement(range(0, s + 1), k - 2):
        x = [s] + sorted(mid, reverse=True) + [0]
        assert x[0] - x[-1] == s and all(x[i] >= x[i + 1] for i in range(k - 1))
        out.append(x)
    return out

print("== 1. 间隙的取值域（k = %d）==" % k)
for s in (1, 2, 3):
    xs = gaps_for_spread(s, k)
    vals = [(x[0] - sum(x) / k, x) for x in xs]
    vals.sort(key=lambda t: t[0])
    lo, hi = vals[0], vals[-1]
    print("  散布 s=%d : 构型数 %3d   间隙 min = %.4f (= s/k = %.4f)   max = %.4f (= s(k-1)/k = %.4f)"
          % (s, len(xs), lo[0], s / k, hi[0], s * (k - 1) / k))
    print("     min 构型 x =", lo[1])
    print("     max 构型 x =", hi[1])

print("\n== 2. 最小正间隙的构型唯一性（s = 1）==")
xs = gaps_for_spread(1, k)
for x in xs:
    print("   x =", x, "  间隙 = %.4f" % (x[0] - sum(x) / k))

print("\n== 3. 该构型的度数、形状与 e（k=8, t=17）==")
t = 17
for W in (10, 51):
    for j in (1, 2):
        d = (j - 1) * t
        for ylast in (0, 1):
            x = [1] * (k - 1) + [0]
            y = [1] * (k - 2) + [ylast]
            nu = [W + xi for xi in x]
            R = [W + yi + d for yi in y]
            lam = R
            e = [lam[i] - lam[i + 1] for i in range(len(lam) - 1)] + [lam[-1]]
            gap = x[0] - sum(x) / k
            print("   W=%2d j=%d y_last=%d : nu=(%d,%d,...,%d)  R=(%d,%d,...,%d)  lam 首行 %d 末行 %d"
                  % (W, j, ylast, nu[0], nu[1], nu[-1], R[0], R[1], R[-1], lam[0], lam[-1]))
            print("        e 非零项:", [(i + 1, v) for i, v in enumerate(e) if v != 0],
                  "  斜率间隙 = %.4f" % gap)

print("\n== 4. (III.69) 精确值：最小点 vs 最小正间隙点（k=8, j=1, delta=0）==")
def h(v):
    return 0.0 if v <= 0 else v * math.log(v) - v

def logH_rect(a, b):
    """矩形 a x b 的 log hook product"""
    s = 0.0
    for i in range(a):
        for j in range(b):
            s += math.log(a - i + b - j - 1)
    return s

for W in (10, 20):
    # 最小点：nu 全 W，lam = rect_{k-1, W}
    lhs0 = k * h(W) - logH_rect(k - 1, W)
    # 最小正间隙点：nu = (W+1)^{k-1}, W；lam = rect_{k-1, W+1}
    lhs1 = (k - 1) * h(W + 1) + h(W) - logH_rect(k - 1, W + 1)
    print("   W=%2d : 最小点 lhs = %9.4f（界 h(nu_1) = %7.4f）" % (W, lhs0, h(W)))
    print("          最小正间隙点 lhs = %9.4f（界 h(nu_1) = %7.4f）" % (lhs1, h(W + 1)))
    print("          两者之差 = %+.4f" % (lhs1 - lhs0))

print("\n注：(III.70) 在两点相同。Σnu = kW + s，kw + a* = k(w) + x_1，而 w = W + zeta，")
print("    故 LHS = s - x_1 - k*zeta + (kW - kW)，在 s = x_1 时恒为 -k*zeta，与散布无关。")