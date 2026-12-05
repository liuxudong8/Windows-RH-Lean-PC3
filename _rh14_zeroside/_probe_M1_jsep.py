# -*- coding: utf-8 -*-
"""
_probe_M1_jsep.py
(M) 大小侧链界对 j 的依赖分离。

源：alpoge_rh_cn.txt
  (III.65)  varsigma = (k + (2j-1)(t+1))/2 ,  W = w - varsigma ,  delta = (j-1)t
  (III.67)  nu_i = W + x_i  (1<=i<=k) ,  R_i = W + y_i + delta (1<=i<k)
  (III.69)  sum_i h(nu_i) - log H(A+) <= h(nu_1) + B*La
  (III.143) hB,j = sum_tau sum_i h(nu_jtau_i) - n_jtau log Omega_E + Ch*f*Nm^2*La + m^3*Lsc
  (III.145) H = hA + sum_j (hB,j - hX,j)
  (d) 端点界  x1 = a_t , w + a_t <= a*rdE

只问一件事：总代价对 m 的幂次是 1 还是 2。
"""
import json, math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT_JSON = r"C:\proj2\_rh14_zeroside\_probe_M1_jsep.json"
OUT_PNG = r"C:\proj2\_rh14_zeroside\_probe_M1_jsep.png"


def h(v):
    """h(v) = v log v - v , h(0)=0"""
    if v <= 0:
        return 0.0
    return v * math.log(v) - v


# ---------------- 参数（取一组满足 (a)(d) 的实数） ----------------
k = 20            # 列数（偶数）
t = 3             # 奇数参数
w = 1000.0        # 该步的基础权重
a_t = 800.0       # 分秩位的阶
a_rdE = 2000.0    # (d): w + a_t <= a*rdE
B = 150.0         # 额外行度数上界（<= a*rdE）
La = math.log(a_rdE)
M_MAX = 200

assert w + a_t <= a_rdE + 1e-9, "(d) 端点界不成立"


# ---------------- (III.65)(III.67) 的 j 依赖 ----------------
def varsigma(j):
    return (k + (2 * j - 1) * (t + 1)) / 2.0

def W_of(j):
    return w - varsigma(j)

def delta_of(j):
    return (j - 1) * t

# x_i: 分秩位 x_1 = a_t, x_k = -b_t, 中间线性下降
b_t = 40.0
x = np.linspace(a_t, -b_t, k)
# y_i 夹在 x_i 与 x_{i+1} 之间（严格交错）
y = 0.5 * (x[:-1] + x[1:])

def nu(j):
    return W_of(j) + x

def R(j):
    return W_of(j) + y + delta_of(j)

j1 = 1
nu1 = nu(j1)
R1 = R(j1)
nuM = nu(M_MAX)
RM = R(M_MAX)

slopes = {
    "varsigma": (varsigma(2) - varsigma(1)),
    "W": (W_of(2) - W_of(1)),
    "delta": (delta_of(2) - delta_of(1)),
    "nu_1": (nu(2)[0] - nu(1)[0]),
    "R_1": (R(2)[0] - R(1)[0]),
}

# W = w - varsigma(j) >= 0  <=>  varsigma(m) <= w  <=>  m <= [(2w-k)/(t+1)+1]/2
J_MAX = int(np.floor(((2 * w - k) / (t + 1) + 1) / 2))

# ---------------- 每步代价与累计 ----------------
# 界 (III.69): C(j) = h(nu_1(j)) + B*La
def C(j):
    return h(W_of(j) + a_t) + B * La

S = np.cumsum([C(j) for j in range(1, M_MAX + 1)])
mm = np.arange(1, M_MAX + 1, dtype=float)

# κ 拟合：log S vs log m，窗口 [50,200]
lo, hi = 50, M_MAX
p = np.polyfit(np.log(mm[lo - 1:hi]), np.log(S[lo - 1:hi]), 1)
kappa_hat = float(p[0])
r2 = float(1 - np.sum((np.log(S[lo - 1:hi]) - np.polyval(p, np.log(mm[lo - 1:hi]))) ** 2)
           / np.sum((np.log(S[lo - 1:hi]) - np.mean(np.log(S[lo - 1:hi]))) ** 2))

# 反事实：若 nu_1 随 j 上升（塔式），斜率取 +(t+1)
S_tower = np.cumsum([h(a_t + (j - 1) * (t + 1)) + B * La for j in range(1, M_MAX + 1)])
p2 = np.polyfit(np.log(mm[lo - 1:hi]), np.log(S_tower[lo - 1:hi]), 1)
kappa_tower = float(p2[0])

# 每步代价是否随 j 下降
C_first = C(1)
C_last = C(min(M_MAX, J_MAX))

res = {
    "parameters": {"k": k, "t": t, "w": w, "a_t": a_t, "a_rdE": a_rdE, "B": B, "La": La,
                   "J_MAX_W_nonneg": J_MAX, "M_MAX": M_MAX},
    "slopes_dC_dj": slopes,
    "per_step_cost": {"C_1": C_first, "C_Jmax": C_last,
                      "decreasing": bool(C_last < C_first)},
    "cumulative": {"S_M": float(S[-1]), "S_M_over_M": float(S[-1] / M_MAX),
                   "S_M_over_M2": float(S[-1] / M_MAX ** 2),
                   "kappa_hat": kappa_hat, "r2": r2},
    "counterfactual_tower": {"kappa_hat": kappa_tower,
                             "S_M_over_M2": float(S_tower[-1] / M_MAX ** 2)},
    "table": [{"m": int(m), "S": float(s), "S_over_m": float(s / m), "S_over_m2": float(s / m ** 2)}
              for m, s in zip(mm[::10], S[::10])],
}

with open(OUT_JSON, "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)

# ---------------- 出图 ----------------
fig, ax = plt.subplots(1, 2, figsize=(13, 5.2))

jj = np.arange(1, min(M_MAX, J_MAX) + 1)
ax[0].plot(jj, [varsigma(j) for j in jj], lw=2, label=r"$\varsigma(j)$  slope $+%d$" % slopes["varsigma"])
ax[0].plot(jj, [delta_of(j) for j in jj], lw=2, label=r"$\delta(j)=(j-1)t$  slope $+%d$" % slopes["delta"])
ax[0].plot(jj, [W_of(j) for j in jj], lw=2, ls="--", label=r"$W(j)=w-\varsigma(j)$  slope $-%.0f$" % abs(slopes["W"]))
ax[0].plot(jj, [nu(j)[0] for j in jj], lw=2, ls="-.", label=r"$\nu_1(j)=W+a_t$  slope $-%.0f$" % abs(slopes["nu_1"]))
ax[0].plot(jj, [R(j)[0] for j in jj], lw=2, ls=":", label=r"$R_1(j)$  slope $%.0f$" % slopes["R_1"])
ax[0].axhline(0, color="k", lw=0.8)
ax[0].set_xlabel(r"step $j$"); ax[0].set_ylabel("value")
ax[0].set_title("(III.65)(III.67): the only $j$-dependence is linear")
ax[0].legend(fontsize=9); ax[0].grid(alpha=.25)

ax[1].loglog(mm, S, lw=2.2, label=r"$S(m)=\sum_{j\leq m} C(j)$,  $\hat\kappa=%.3f$" % kappa_hat)
ax[1].loglog(mm, S_tower, lw=1.8, ls="--", label=r"tower counterfactual, $\hat\kappa=%.3f$" % kappa_tower)
ax[1].loglog(mm, S[0] * mm, "k:", lw=1, label=r"$\propto m$  ($\kappa=1$)")
ax[1].loglog(mm, S[0] * mm ** 2, "r:", lw=1, label=r"$\propto m^2$  ($\kappa=2$)")
ax[1].set_xlabel(r"chain length $m$"); ax[1].set_ylabel("cumulative cost")
ax[1].set_title("cumulative cost vs chain length")
ax[1].legend(fontsize=9); ax[1].grid(alpha=.25, which="both")

plt.tight_layout()
plt.savefig(OUT_PNG, dpi=150)
print("kappa_hat =", round(kappa_hat, 4), " R2 =", round(r2, 6))
print("tower kappa =", round(kappa_tower, 4))
print("slopes:", {kk: round(vv, 3) for kk, vv in slopes.items()})
print("C(1) =", round(C_first, 2), " C(end) =", round(C_last, 2), " decreasing:", C_last < C_first)
print("S(M)/M =", round(S[-1] / M_MAX, 2), " S(M)/M^2 =", round(S[-1] / M_MAX ** 2, 3))
print("wrote", OUT_JSON)
print("wrote", OUT_PNG)