# -*- coding: utf-8 -*-
"""(II.44) 的间隙 = 最大斜率 - 平均斜率；最小点处恒为零。
核验：随机整数矩阵上 gap >= 0，且 gap = 0 当且仅当奇异值全等。"""
import numpy as np

np.random.seed(11)

def gap_and_check(T):
    s = np.linalg.svd(T, compute_uv=False)
    s = s[s > 1e-12]
    r = len(s)
    d = abs(np.linalg.det(T))
    lhs = (1.0 / r) * np.log(d)
    rhs = np.log(s.max())
    return lhs, rhs, rhs - lhs, s

print("== 1. 源稿的例子 T = diag(6, 10), L = M = Z^2 ==")
T = np.diag([6.0, 10.0])
lhs, rhs, g, s = gap_and_check(T)
print("  (1/r)log[M:T(L)] = %.6f    log|T| = %.6f    gap = %.6f" % (lhs, rhs, g))
print("  源稿写的是 (1/2)log60 <= log10，即 %.4f <= %.4f" % (lhs, rhs))

print("\n== 2. 随机整数矩阵：gap >= 0，且 gap = 0 仅当奇异值全等 ==")
bad = 0
zero_cases = 0
for _ in range(4000):
    r = np.random.randint(2, 7)
    T = np.random.randint(-9, 10, size=(r, r)).astype(float)
    if abs(np.linalg.det(T)) < 1e-9:
        continue
    lhs, rhs, g, s = gap_and_check(T)
    if g < -1e-9:
        bad += 1
    if abs(g) < 1e-9:
        zero_cases += 1
        assert (s.max() - s.min()) / s.max() < 1e-9
print("  违反 gap>=0 的样本：%d" % bad)
print("  gap=0 的样本：%d（全部奇异值相等，断言通过）" % zero_cases)

print("\n== 3. 最小点：nu_i 全等 => Gram = W^2 I => 奇异值全等 ==")
for W in (10, 51, 87):
    T = W * np.eye(7) * 1.0
    lhs, rhs, g, s = gap_and_check(T)
    print("  W=%2d : 奇异值 %s...   gap = %.3e" % (W, s[:2], g))

print("\n== 4. 散布与间隙（k = 8，斜率 x_i，gap = max - mean）==")
k = 8
cases = {
    "最小解 x ≡ 0": [0] * k,
    "最小非零散布 x=(1,0,...,0)": [1] + [0] * (k - 1),
    "均匀步长 1": [k - 1 - i for i in range(k)],
    "40 号式 x=(14,12,...,0)": [14 - 2 * i for i in range(k)],
}
print("  %-34s %6s %9s %9s" % ("构型", "散布", "间隙", "间隙/散布"))
for name, x in cases.items():
    sp = x[0] - x[-1]
    gp = x[0] - np.mean(x)
    print("  %-34s %6.1f %9.4f %9.3f" % (name, sp, gp, (gp / sp if sp else float('nan'))))