# -*- coding: utf-8 -*-
"""造数 v2：改用 Ranks 全约束可行的参数 (k,m,t,ord)=(8,4,17,3)。
检验 (a)-(e) 是否可满足，以及 38 号的 a_t+b_t>=2k-2 是否被 (b)(c)(d) 蕴含。"""
from fractions import Fraction as F
import json

def ranks_check(k, m, t, o):
    return {
        'k even': k % 2 == 0, 'm even': m % 2 == 0, 't odd': t % 2 == 1,
        '2<=m': 2 <= m, 'm+3<=k': m + 3 <= k,
        'k+m-1+5<=t': k + m - 1 + 5 <= t, '3m<t': 3 * m < t,
        'm<=2o': m <= 2 * o, '2o<=k': 2 * o <= k,
        'm^2<=k+m(t+1)': m * m <= k + m * (t + 1),
    }

print("=== [1] Ranks 可行性扫描 ===")
feas = []
for k in range(4, 15, 2):
    for m in range(2, 9, 2):
        for t in range(1, 31, 2):
            for o in range(1, k // 2 + 1):
                c = ranks_check(k, m, t, o)
                if all(c.values()):
                    feas.append((k, m, t, o))
print("  可行组合数 =", len(feas), " 最小若干个:", feas[:6])

K, M, T, O = 8, 4, 17, 3
c = ranks_check(K, M, T, O)
print("  选用 k=%d m=%d t=%d ord=%d -> %s %s" % (K, M, T, O, all(c.values()),
      [a for a, b in c.items() if not b]))
k, m, t, o = K, M, T, O
def N(j): return k + j * (t + 1)

# 最小数据
U = [F(k + 1 - 2 * i, 2) for i in range(1, k + 1)]
V = [F(k - 2 * i, 2) for i in range(1, k)]
b0 = F(int(-U[-1]) + 1)
B = [b0 + l * (t + 3) for l in range(m)]
E = [B[l] + F(t + 3, 2) for l in range(m)]

print("\n=== [2] 造出来的数据 ===")
print("  u_1..u_k =", " ".join(str(v) for v in U))
print("  v_1..v_{k-1} =", " ".join(str(v) for v in V))
print("  b =", " ".join(str(v) for v in B))
print("  e =", " ".join(str(v) for v in E))

ck = {
    'u_gt_v': all(V[i] < U[i] for i in range(k - 1)),
    'v_gt_u': all(U[i + 1] < V[i] for i in range(k - 1)),
    'u_last_gt': -B[0] < U[-1],
    'gap_be': all(E[l] - B[l] >= F(t + 3, 2) for l in range(m)),
    'gap_eb': all(B[l + 1] - E[l] >= F(t + 3, 2) for l in range(m - 1)),
    'e_int': all(x.denominator == 1 for x in E),
    'u_half': all((x - F(1, 2)).denominator == 1 for x in U),
    'v_int': all(x.denominator == 1 for x in V),
    'b_int': all(x.denominator == 1 for x in B),
}
print("\n=== [3] HCParam 九条 ===")
for a2, b2 in ck.items():
    print("  %-10s %s" % (a2, b2))

def x(i1): return U[i1 - 1] - F(k + 1 - 2 * i1, 2)
def y(i1): return V[i1 - 1] - F(k - 2 * i1, 2)
zeta = lambda j: F(k + (2 * j - 1) * (t + 1), 2)

print("\n=== [4] (a)(c)(d)(e) ===")
print("  x_i =", [str(x(i)) for i in range(1, k + 1)], "全 0:", all(x(i) == 0 for i in range(1, k + 1)))
print("  y_i =", [str(y(i)) for i in range(1, k)], "全 0:", all(y(i) == 0 for i in range(1, k)))
for j in (1, 2, 3):
    W = zeta(1) - zeta(1)
    w = zeta(j) - W
    nu = [W + x(i) for i in range(1, k + 1)]
    R = [W + y(i) + (j - 1) * t for i in range(1, k)]
    print("  j=%d  w=%s  W=0  nu=%s  R=%s  非负整数:%s" % (
        j, w, [str(v) for v in nu][:3] + ['...'], [str(v) for v in R][:3] + ['...'],
        all(v.denominator == 1 and v >= 0 for v in nu + R)))
at, bt = x(1), -x(k)
print("  a_t = %s, b_t = %s, a_t+b_t = %s" % (at, bt, at + bt))
print("  (d) 分秩位四条:", at == x(1), -bt == x(k), y(k - 1) >= 0, y(1) <= F(10))
print("  (d) 寻常位两条: x_1<=Delta %s, x_k>=0 %s" % (x(1) <= F(10), x(k) >= 0))

print("\n=== [5] 38 号的链被推翻 ===")
G = [U[i] - V[i] for i in range(k - 1)]
H = [V[i] - U[i + 1] for i in range(k - 1)]
print("  g_i = u_i-v_i =", " ".join(str(g) for g in G))
print("  h_i = v_i-u_{i+1} =", " ".join(str(g) for g in H))
print("  x_i-y_i = g_i-1/2 =", " ".join(str(g - F(1, 2)) for g in G))
print("  y_i-x_{i+1} = h_i-1/2 =", " ".join(str(g - F(1, 2)) for g in H))
print("  恒等式 x_1-x_k = sum(g+h)-(k-1) :", sum(G) + sum(H) - (k - 1) == x(1) - x(k),
      "=", sum(G) + sum(H) - (k - 1))
print("  2k-2 = %d, 实测 a_t+b_t = %s -> 38 号的不等式 %s" % (
    2 * k - 2, at + bt, "成立" if at + bt >= 2 * k - 2 else "不成立"))

print("\n=== [6] 间隙宽度与 a_t+b_t 的完整关系 ===")
for pad in [0, 1, 2, 3]:
    g = F(1, 2) + pad
    val = 2 * (k - 1) * g - (k - 1)
    print("  全部间隙 = %-4s -> a_t+b_t = %-5s ; 2k-2=%d ?" % (g, val, 2 * k - 2))

print("\n=== [7] 37 号那条路不受影响 ===")
print("  a*rdE >= w + a_t >= w 且 w >= zeta(j) >= zeta(1) = %s = k/2 + %s" % (zeta(1), zeta(1) - F(k, 2)))
print("  只用到 (a) 的 W>=0、(d) 的 a_t>=0、(e)；不经 (b)(c)，故 37 号成立而 38 号不成立")

print("\n=== [8] 同一组数据在 Lean 归一化下 ===")
def uW(i0):
    if 1 <= i0 and i0 + 1 < k:
        return V[i0 - 1] - F(1, 2)
    return U[i0]
xl = [uW(i0) + i0 + F(1, 2) for i0 in range(k)]
aT, bT = U[0] - F(k - 1, 2), -U[-1] - F(k - 1, 2)
print("  x_Lean =", " ".join(str(v) for v in xl), "恒等于 k/2:", all(v == F(k, 2) for v in xl))
print("  aT=%s bT=%s, x_0=aT+k/2=%s, x_{k-1}=-bT+k/2=%s, 跨度=%s=aT+bT" % (
    aT, bT, aT + F(k, 2), -bT + F(k, 2), xl[0] - xl[-1]))

json.dump({
    'params': {'k': k, 'm': m, 't': t, 'ord': o},
    'ranks_ok': all(c.values()), 'hcparam_ok': all(ck.values()),
    'u': [str(v) for v in U], 'v': [str(v) for v in V],
    'b': [str(v) for v in B], 'e': [str(v) for v in E],
    'a_t': str(at), 'b_t': str(bt), 'a_t_plus_b_t': str(at + bt),
    'claimed_2k_minus_2': 2 * k - 2,
    'chain_identity': 'x_1-x_k = sum(g+h)-(k-1)',
}, open(r'C:\proj2\_rh14_zeroside\_probe_M1_instance.json', 'w', encoding='utf-8'),
    ensure_ascii=False, indent=2)
print("\nsaved")