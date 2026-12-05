# -*- coding: utf-8 -*-
"""核验反解公式：
    e_i     = v_i - v_{i+1} - 1     (1 <= i <= k-2)
    e_{k-1} = W + delta + v_{k-1} + (k-2)/2
在任意满足交错+整数性的 (u,v) 上成立。"""
import random
from fractions import Fraction as F

def rows_to_e(lam):
    lam = list(lam) + [0]
    return [lam[i] - lam[i + 1] for i in range(len(lam) - 1)]

random.seed(7)
bad = 0
tested = 0
for trial in range(2000):
    k = random.choice([4, 6, 8, 10])
    t = random.choice([1, 3, 5, 17])
    j = random.randint(1, 4)
    W = random.randint(0, 30)
    d = (j - 1) * t
    U = [F(k + 1 - 2 * i, 2) for i in range(1, k + 1)]
    V = [F(k - 2 * i, 2) for i in range(1, k)]
    # 随机造 x（非增、整数）、y（夹在中间、整数）
    x = [0] * k
    step = 0
    for i in range(k - 1):
        step -= random.choice([0, 1, 2])     # x 非增，整数
        x[i + 1] = step
    y = [0] * (k - 1)
    for i in range(k - 1):
        lo, hi = x[i + 1], x[i]
        y[i] = random.randint(lo, hi) if lo <= hi else lo
    u = [U[i] + x[i] for i in range(k)]
    v = [V[i] + y[i] for i in range(k - 1)]
    # 交错 u_i > v_i > u_{i+1}
    ok = all(u[i] > v[i] > u[i + 1] for i in range(k - 1))
    if not ok:
        continue
    # 度数
    nu = [W + x[i] for i in range(k)]
    R = [W + y[i] + d for i in range(k - 1)]
    if min(R) < 0 or min(nu) < 0:
        continue
    lam = R                       # A+ 的 k-1 行（源稿 "k-1 of the rows"）
    if any(lam[i] < lam[i + 1] for i in range(len(lam) - 1)):
        continue
    e = rows_to_e(lam)
    pred = [int(v[i] - v[i + 1] - 1) for i in range(k - 2)]
    pred.append(int(W + d + v[k - 2] + F(k - 2, 2)))
    tested += 1
    if e[:len(pred)] != pred:
        bad += 1
        if bad <= 3:
            print("MISMATCH k=%d t=%d j=%d W=%d" % (k, t, j, W))
            print("  v=", [str(z) for z in v])
            print("  e   =", e)
            print("  pred=", pred)

print("tested=%d  mismatch=%d" % (tested, bad))
print("\n另核：e_i >= 0 是否自动成立（即 A+ 自动是 partition）")
neg = 0
for trial in range(5000):
    k = random.choice([4, 6, 8])
    U = [F(k + 1 - 2 * i, 2) for i in range(1, k + 1)]
    V = [F(k - 2 * i, 2) for i in range(1, k)]
    x = [0] * k
    for i in range(k - 1):
        x[i + 1] = x[i] - random.choice([0, 1, 2, 3])
    y = [random.randint(x[i + 1], x[i]) for i in range(k - 1)]
    u = [U[i] + x[i] for i in range(k)]
    v = [V[i] + y[i] for i in range(k - 1)]
    if not all(u[i] > v[i] > u[i + 1] for i in range(k - 1)):
        continue
    if any(v[i] - v[i + 1] - 1 < 0 for i in range(k - 2)):
        neg += 1
print("违反 e_i>=0 的样本数 =", neg)
print("=> y_i >= x_{i+1} >= y_{i+1} 使 y 非增，e_i = y_i - y_{i+1} >= 0 自动成立")