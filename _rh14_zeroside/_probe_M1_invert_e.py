# -*- coding: utf-8 -*-
"""最小解上反解 e <-> u,v。
输出：(1) (III.66) 的分解读法；(2) 最小点的 lambda 与 e；(3) H(A+) 闭式校验；
      (4) e 不可能是 u,v 的函数（反例）；(5) 精确余量。
"""
import math
from fractions import Fraction as F

# ---------- 0. 校验 (E1) 约定：e=(2,1,1) -> 行长 (4,2,1) ----------
def rows_from_e(e):
    s, out = 0, []
    for x in reversed(e):
        s += x
        out.append(s)
    return list(reversed(out))

def e_from_rows(lam):
    lam = list(lam) + [0]
    return [lam[i] - lam[i + 1] for i in range(len(lam) - 1)]

def hook_product(lam):
    lam = [p for p in lam if p > 0]
    if not lam:
        return 1
    conj = [sum(1 for p in lam if p >= j) for j in range(1, lam[0] + 1)]
    H = 1
    for i, p in enumerate(lam):
        for j in range(1, p + 1):
            H *= (p - j) + (conj[j - 1] - i)   # i 0-based：hook = arm + leg，已含 1
    return H

e0 = [2, 1, 1]
print("== 0. 约定校验 ==")
print("  e=(2,1,1) -> rows", rows_from_e(e0), " total", sum(j * x for j, x in enumerate(e0, 1)))
print("  e_from_rows((4,2,1)) =", e_from_rows([4, 2, 1]))
print("  H((4,2,1)) =", hook_product([4, 2, 1]), " (38号记 144)")

# ---------- 1. 最小解 ----------
k, m, t = 8, 4, 17
def zeta(j):
    return F(k + (2 * j - 1) * (t + 1), 2)

print("\n== 1. 最小解的阶梯分解 ==")
U = [F(k + 1 - 2 * i, 2) for i in range(1, k + 1)]      # i=1..k
V = [F(k - 2 * i, 2) for i in range(1, k)]              # i=1..k-1
u = list(U)
v = list(V)
x = [u[i] - U[i] for i in range(k)]
y = [v[i] - V[i] for i in range(k - 1)]
print("  u_i = (k+1-2i)/2 :", [str(z) for z in U[:4]], "...", str(U[-1]))
print("  v_i = (k-2i)/2   :", [str(z) for z in V[:4]], "...", str(V[-1]))
print("  x == 0 ?", all(z == 0 for z in x), " y == 0 ?", all(z == 0 for z in y))
print("  u_i - v_i = 1/2 全等 ?", all(u[i] - v[i] == F(1, 2) for i in range(k - 1)))
print("  v_i - u_{i+1} = 1/2 全等 ?", all(v[i] - u[i + 1] == F(1, 2) for i in range(k - 1)))
print("  => (b)(c) 的全部作用就是把 1/2 这个免费间隙抬到 0："
      "x_i>=y_i>=x_{i+1} <=> g_i,h_i >= 1/2")

# ---------- 2. 最小点 lambda 与 e ----------
print("\n== 2. 最小点的形状与指数 ==")
for (j, w) in [(1, 100), (3, 100), (3, 120)]:
    z = zeta(j); W = F(w) - z; d = (j - 1) * t
    assert W >= 0
    nu = [W] * k
    R = [W + d] * (k - 1)
    lam = R + [nu[k - 1]]
    assert all(int(p) == p for p in lam)
    lam = [int(p) for p in lam]
    e_ = e_from_rows(lam)
    nz = [(i + 1, val) for i, val in enumerate(e_) if val != 0]
    H = hook_product(lam)
    # 闭式：lambda = ((W+d)^{k-1}, W)
    #   H = W! * prod_{a=0}^{k-2} prod_{b=0}^{W-1} (a+b+d+2)
    #          * prod_{a=0}^{k-2} prod_{c=0}^{d-1} (a+c+1)
    Hc = math.factorial(int(W))
    for a in range(k - 1):
        for b in range(int(W)):
            Hc *= (a + b + d + 2)
        for c in range(d):
            Hc *= (a + c + 1)
    print("  j=%d w=%d: zeta=%s W=%d delta=%d" % (j, w, z, W, d))
    print("     lambda = (%d,%d,...,%d)  [%d 行, 末行 %d]" % (lam[0], lam[1], lam[-1], len(lam), lam[-1]))
    print("     e 的非零项:", nz, "  预测: e_{k-1}=delta=%d, e_k=W=%d" % (d, int(W)))
    print("     log H 数值 = %.6f  vs 闭式 = %.6f   %s"
          % (math.log(H), math.log(Hc), "一致" if H == Hc else "**不一致**"))

# ---------- 3. e 不是 u,v 的函数 ----------
print("\n== 3. e 不可能是 (u,v) 的函数 ==")
print("  取同一组 u,v（最小解，x=y=0），只改 w：")
for w in (100, 120):
    z = zeta(3); W = int(F(w) - z); d = 2 * t
    lam = [W + d] * (k - 1) + [W]
    e_ = e_from_rows(lam)
    print("    w=%d -> W=%2d -> e_k = %d ; u,v 完全相同" % (w, W, e_[k - 1]))
print("  同一 (u,v) 给出不同 e => 不存在映射 e = f(u,v)。")
print("  正确的依赖：e = f(u,v,W,delta)，中间的桥就是 (III.67)。")

# ---------- 4. 精确余量 ----------
print("\n== 4. (III.69) 在最小点的精确余量 ==")
def h(vv):
    return 0.0 if vv <= 0 else vv * math.log(vv) - vv
for j in (1, 2, 3):
    d = (j - 1) * t
    for W in (10, 20):
        lam = [W + d] * (k - 1) + [W]
        H = hook_product(lam)
        lhs = k * h(W) - math.log(H)
        print("  j=%d W=%2d delta=%2d : sum h(nu) - log H = %9.3f  (界 h(nu_1)+BLa >= %8.3f)"
              % (j, W, d, lhs, h(W)))
print("  => 余量全为负，最小点在 (III.69) 上不紧；紧的是 (III.68) 的等号（delta=0）。")