# -*- coding: utf-8 -*-
"""
_probe_M1_dgeo.py
(d) 的组合自检：端点 + 交错 + 非负 + (III.70) 盒数界，是否自洽；
以及在真实量级下（k = x^{9/2}, w ~ ς ~ k/2）(a) 与 (d) 是否相容。

源（alpoge_rh_cn.txt）:
  (III.65) ς(j) = [k+(2j-1)(t+1)]/2 , W = w - ς , δ = (j-1)t
  (III.67) ν_i = W + x_i , R_i = W + y_i + δ
  输入(a) W >= 0 ; (c) k 偶、t 奇、w 整 ; (d) x_1=a_t, x_k=-b_t, 0<=b_t<=W
  (III.70) Σν_i - k w - a* <= k(ς+Δ) + w + B
  (III.69) Σh(ν_i) - log H <= h(a_t) + (w+B)La   （本文不用，留给 jsep）
"""
import json
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT_JSON = r"C:\proj2\_rh14_zeroside\_probe_M1_dgeo.json"
OUT_PNG = r"C:\proj2\_rh14_zeroside\_probe_M1_dgeo.png"
LN10 = math.log(10.0)


# ---------------- 第一部分：小整数上的纯组合自检 ----------------
def chain_exists(a_t, b_t, k):
    """是否存在整数 x_1=a_t >= y_1 >= x_2 >= ... >= y_{k-1} >= x_k=-b_t。
    取最省的做法：全部取端点值（弱不等式允许等号）。"""
    if k < 2:
        return False, []
    if a_t < -b_t:
        return False, []
    xs = [a_t] + [-b_t] * (k - 1)
    ys = [-b_t] * (k - 1)
    # 校验 x_i >= y_i >= x_{i+1}
    ok = all(xs[i] >= ys[i] >= xs[i + 1] for i in range(k - 1))
    return ok, list(zip(xs, ys))


def check_shell(k, t, w, a_t, b_t, delta_box, B, j):
    """返回该 j 上四条约束的余量（<=0 表示违反）。"""
    varsigma = (k + (2 * j - 1) * (t + 1)) / 2.0
    W = w - varsigma
    ok_chain, _ = chain_exists(a_t, b_t, k)
    m_a = W                      # (a) W >= 0
    m_bt = W - b_t               # 0 <= b_t <= W
    # (III.70): Σx_i <= 2kς + kΔ + w + B + a*   取 Σx_i 的最大可能 = k*a_t
    m_box = (2 * k * varsigma + k * delta_box + w + B + a_t) - k * a_t
    return {"j": j, "varsigma": varsigma, "W": W, "chain": ok_chain,
            "margin_W": m_a, "margin_bt": m_bt, "margin_box": m_box}


small = []
k0, t0, w0, at0, bt0, dl0, B0 = 20, 3, 1000.0, 800.0, 40.0, 20.0, 150.0
for j in (1, 50, 100, 200):
    small.append(check_shell(k0, t0, w0, at0, bt0, dl0, B0, j))

# 反例：b_t > W
bad = check_shell(k0, t0, w0, at0, 1200.0, dl0, B0, 1)


# ---------------- 第二部分：真实量级下的相容窗口 ----------------
# 量级：k = x^{9/2}, m = x^{1/2}, a = x*b, b = exp(x^eps), a_t = x, b_t = 1e4, rd_E = 1
def window(x, eps, log10_bt=4.0):
    """全程 log10 运算，避免 k=x^4.5 溢出。"""
    Lsc = 10 ** (eps * math.log10(x))
    log10_b = Lsc / LN10
    log10_a = math.log10(x) + log10_b
    log10_k = 4.5 * math.log10(x)
    log10_sigma = log10_k - math.log10(2.0)
    log10_at = math.log10(x)
    # 下界 w >= ς(m) + b_t
    lo = np.logaddexp(log10_sigma * LN10, log10_bt * LN10) / LN10
    # 上界 w <= a*rd_E - a_t = a(1 - a_t/a)
    ratio = 10 ** (log10_at - log10_a)          # a_t/a = 1/b，极小
    hi = log10_a + math.log10(1.0 - ratio) if ratio < 1 else -1e9
    return {"x": float(x), "eps": float(eps), "lo_w": float(lo), "hi_w": float(hi),
            "open": bool(hi > lo), "gap": float(hi - lo),
            "log10_k": float(log10_k), "log10_b": float(log10_b)}


xs = np.logspace(2, 30, 141)
rows = []
for eps in (0.10, 0.20, 0.30, 0.50):
    for x in xs:
        rows.append(window(x, eps))

# 每个 eps 的开门阈值（hi 与 lo 交叉处）
def find_threshold(eps):
    lo_x, hi_x = 2.0, 30.0
    for _ in range(200):
        mid = 0.5 * (lo_x + hi_x)
        if window(10 ** mid, eps)["open"]:
            hi_x = mid
        else:
            lo_x = mid
    return 10 ** hi_x

thr = {eps: find_threshold(eps) for eps in (0.10, 0.20, 0.30, 0.50)}

# 理论式：窗口开 ⇔ log10 b >= 3.5 log10 x - log10 2  ⇒ x^eps >= (3.5 ln x - ln 2)
theory = {}
for eps in (0.10, 0.20, 0.30, 0.50):
    lo, hi = 2.0, 40.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        val = (10 ** mid) ** eps - (3.5 * mid * LN10 - math.log(2.0))
        if val >= 0:
            hi = mid
        else:
            lo = mid
    theory[eps] = 10 ** hi

res = {
    "part1_small_shell": {
        "parameters": {"k": k0, "t": t0, "w": w0, "a_t": at0, "b_t": bt0, "Delta": dl0, "B": B0},
        "rows": small,
        "all_feasible": all(r["margin_W"] >= 0 and r["margin_bt"] >= 0 and r["margin_box"] >= 0 for r in small),
        "counterexample_bt_gt_W": bad,
    },
    "part2_magnitude": {
        "note": "k=x^4.5, m=x^0.5, a=x*b, b=exp(x^eps), a_t=x, b_t=1e4, rd_E=1",
        "threshold_x_open": thr,
        "threshold_x_theory": theory,
        "agreement_log10": {eps: math.log10(thr[eps] / theory[eps]) for eps in thr},
    },
    "table": [r for r in rows[::10]],
}

with open(OUT_JSON, "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)

# ---------------- 出图 ----------------
fig, ax = plt.subplots(1, 2, figsize=(13.5, 5.2))

# 左：窗口判据 M(x,eps) = log10 b - (3.5 log10 x - log10 2)
for eps, style in zip((0.10, 0.20, 0.30, 0.50), ("-", "--", "-.", ":")):
    ms = []
    for x in xs:
        lb = (10 ** (eps * math.log10(x))) / LN10
        ms.append(lb - (3.5 * math.log10(x) - math.log10(2.0)))
    ax[0].plot(xs, ms, style, lw=2, label=r"$\epsilon=%g$" % eps)
ax[0].axhline(0, color="k", lw=1)
ax[0].set_xscale("log")
ax[0].set_ylim(-8, 6)
ax[0].set_xlabel("x")
ax[0].set_ylabel(r"$\log_{10} b\,-\,(3.5\log_{10} x-\log_{10} 2)$")
ax[0].set_title("window opens when the margin crosses 0")
ax[0].legend(fontsize=9); ax[0].grid(alpha=.25, which="both")

# 右：阈值 x0(eps) 随 eps
epss = np.linspace(0.10, 0.50, 17)
x0 = [find_threshold(float(e)) for e in epss]
ax[1].semilogy(epss, x0, "o-", lw=1.8, ms=4, label=r"$x_0(\epsilon)$: window opens")
for e in (0.10, 0.20, 0.30, 0.50):
    ax[1].annotate("$\\epsilon=%g$\n$x_0=%.1e$" % (e, thr[e]), (e, thr[e]),
                   textcoords="offset points", xytext=(8, 6), fontsize=8)
ax[1].set_xlabel(r"$\epsilon$"); ax[1].set_ylabel(r"$x_0(\epsilon)$")
ax[1].set_title(r"(a)+(d) compatible only for $x\geq x_0(\epsilon)$")
ax[1].legend(fontsize=9); ax[1].grid(alpha=.25, which="both")

plt.tight_layout()
plt.savefig(OUT_PNG, dpi=150)

print("part1 all feasible:", res["part1_small_shell"]["all_feasible"])
print("part1 rows:", [(r["j"], round(r["margin_W"], 1), round(r["margin_bt"], 1), round(r["margin_box"], 1)) for r in small])
print("counterexample b_t>W:", round(bad["margin_bt"], 1))
print("threshold x (numerical):", {k: "%.3e" % v for k, v in thr.items()})
print("threshold x (theory)   :", {k: "%.3e" % v for k, v in theory.items()})
print("log10 ratio:", {k: round(v, 3) for k, v in res["part2_magnitude"]["agreement_log10"].items()})
print("wrote", OUT_JSON)
print("wrote", OUT_PNG)