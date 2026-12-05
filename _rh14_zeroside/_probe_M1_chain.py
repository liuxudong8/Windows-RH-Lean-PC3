# -*- coding: utf-8 -*-
"""(E1)(E2) 具体化的第一台机器：
   1) E1 的指数向量 e -> 图 A+ 的行长 λ（列计数）；
   2) (b)(c)(d) 的链式形状 -> a_t+b_t 的下界；
   3) 用该下界收紧 (a)+(d) 的相容阈值。
"""
import json
import math

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT_JSON = r"C:\proj2\_rh14_zeroside\_probe_M1_chain.json"
OUT_PNG = r"C:\proj2\_rh14_zeroside\_probe_M1_chain.png"
LN10 = math.log(10)

res = {}

# ---------------- Part A：E1 的列计数图 ----------------
import sympy as sp

s = 3
e = [2, 1, 1]
X = sp.Matrix(s, s, lambda i, j: sp.Symbol("x%d%d" % (i + 1, j + 1)))
poly = sp.expand(sp.prod([sp.expand(X[: i + 1, : i + 1].det()) ** e[i] for i in range(s)]))
P = sp.Poly(poly, *sorted(poly.free_symbols, key=str))
cols = [[sp.Symbol("x%d%d" % (r + 1, c + 1)) for r in range(s)] for c in range(s)]
coldeg = []
for c in range(s):
    idx = [P.gens.index(v) for v in cols[c]]
    degs = {sum(m[i] for i in idx) for m in P.monoms()}
    assert len(degs) == 1, (c, degs)
    coldeg.append(degs.pop())
lam = [sum(e[i] for i in range(j, s)) for j in range(s)]
res["partA"] = {"e": e, "col_degrees": coldeg, "lambda_by_formula": lam,
                "match": coldeg == lam,
                "total_degree": sum(i * e[i - 1] for i in range(1, s + 1)),
                "sum_lambda": sum(lam)}


def conj(p):
    return [sum(1 for x in p if x >= j) for j in range(1, p[0] + 1)] if p else []


def hookprod(p):
    c = conj(p)
    H = 1
    for i, row in enumerate(p):
        for j in range(row):
            H *= (row - j) + (c[j] - i) - 1
    return H


res["partA"]["hook_A_plus"] = hookprod(lam)

# ---------------- Part B：链的形状与 a_t+b_t 的下界 ----------------
# 链：x_1 >= y_1 >= x_2 >= ... >= y_{k-1} >= x_k，共 2k-1 个整数节点，2k-2 条链
k, t = 6, 3


def minimal_chain(k):
    """最小跨度的链：所有链差恰为 1，顶端 2k-2、底端 0。"""
    top = 2 * k - 2
    nodes = [top - i for i in range(2 * k - 1)]
    xs = nodes[0::2]
    ys = nodes[1::2]
    return xs, ys


xs, ys = minimal_chain(k)
a_t = xs[0]
b_t = -xs[-1]
res["partB"] = {
    "k": k,
    "x": xs, "y": ys,
    "a_t": a_t, "b_t": b_t,
    "spread": a_t + b_t,
    "lower_bound_2k_minus_2": 2 * k - 2,
    "gap_all_one": all(xs[i] - ys[i] == 1 for i in range(k - 1)) and all(ys[i] - xs[i + 1] == 1 for i in range(k - 1)),
}

# 随机搜索确认下界
rng = np.random.default_rng(20261205)
best = None
for _ in range(20000):
    gaps = rng.integers(1, 4, size=2 * k - 2)
    nodes = np.concatenate([[0], np.cumsum(gaps)])[::-1]
    xs_r = nodes[0::2]
    ys_r = nodes[1::2]
    sp_ = int(xs_r[0] - xs_r[-1])
    best = sp_ if best is None else min(best, sp_)
res["partB"]["random_min_spread"] = int(best)

# 用最小链算 ν、R 与 H(A+) 随 j 的变化（取 w = ς，即 W = 0）
def zeta(k, t, j):
    return (k + (2 * j - 1) * (t + 1)) // 2


rows = []
for j in (1, 5, 20, 100):
    w = zeta(k, t, j)
    W = w - zeta(k, t, j)
    delta = (j - 1) * t
    nu = [W + x for x in xs]
    R = [W + y + delta for y in ys]
    ok_nonneg = min(nu) >= 0 and min(R) >= 0
    ok_chain = all(R[i] >= nu[i + 1] for i in range(k - 1)) and all(R[i] >= R[i + 1] for i in range(k - 2))
    rows.append({"j": j, "W": W, "delta": delta, "nu": nu, "R": sorted(R, reverse=True),
                 "nonneg": bool(ok_nonneg), "chain": bool(ok_chain),
                 "logH": math.log(hookprod(sorted(R, reverse=True)))})
res["partB"]["rows"] = rows

# ---------------- Part C：收紧后的阈值 ----------------
def threshold(eps, sharp=True, lo=1.5, hi=40.0):
    """解 log10 b >= log10 C + 3.5 log10 x，C=2（sharp）或 1/2（旧）。"""
    def margin(lx):
        x = 10 ** lx
        lb = (10 ** (eps * lx)) / LN10
        C = 2.0 if sharp else 0.5
        return lb - (3.5 * lx + math.log10(C))
    a, b_ = lo, hi
    if margin(a) > 0:
        return 10 ** a
    for _ in range(200):
        m = 0.5 * (a + b_)
        if margin(m) > 0:
            b_ = m
        else:
            a = m
    return 10 ** (0.5 * (a + b_))


thr = {}
for eps in (0.10, 0.20, 0.30, 0.50):
    thr[str(eps)] = {"sharp": threshold(eps, True), "old": threshold(eps, False)}
res["partC"] = thr

with open(OUT_JSON, "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)

# ---------------- 出图 ----------------
fig, ax = plt.subplots(1, 2, figsize=(13.0, 4.9))

eps_grid = np.linspace(0.10, 0.50, 11)
sh = [threshold(float(e), True) for e in eps_grid]
ol = [threshold(float(e), False) for e in eps_grid]
ax[0].semilogy(eps_grid, sh, "o-", ms=5, lw=2, label=r"sharp: $a\geq 2k$, i.e. $b\geq 2x^{3.5}$")
ax[0].semilogy(eps_grid, ol, "s--", ms=5, mfc="none", label=r"old: $a\gtrsim k/2$, i.e. $b\geq x^{3.5}/2$")
for e, v in zip(eps_grid, sh):
    ax[0].annotate("%.2e" % v, (e, v), textcoords="offset points", xytext=(6, -2), fontsize=7)
ax[0].set_xlabel(r"$\epsilon$"); ax[0].set_ylabel(r"$x_0(\epsilon)$")
ax[0].set_title("constant $\\times4$ moves $x_0$ by $\\leq 21\\%$")
ax[0].legend(fontsize=8.5, loc="upper right"); ax[0].grid(alpha=.25, which="both")

nodes = [2 * k - 2 - i for i in range(2 * k - 1)]
ax[1].plot(range(2 * k - 1), nodes, "o-", lw=1.6, ms=6)
for i in range(k):
    ax[1].annotate("$x_{%d}$" % (i + 1), (2 * i, 2 * k - 2 - 2 * i),
                   textcoords="offset points", xytext=(0, 9), fontsize=9, ha="center")
for i in range(k - 1):
    ax[1].annotate("$y_{%d}$" % (i + 1), (2 * i + 1, 2 * k - 3 - 2 * i),
                   textcoords="offset points", xytext=(0, -16), fontsize=9, ha="center")
ax[1].axhline(0, color="gray", lw=.8, ls=":")
ax[1].set_ylim(-1.5, 2 * k)
ax[1].set_xlabel("position in the interlaced chain $x_1\\geq y_1\\geq x_2\\geq\\cdots\\geq x_k$")
ax[1].set_ylabel("value")
ax[1].set_title(r"minimal chain ($k=6$): every gap $=1$, $a_t+b_t=2k-2$")
ax[1].grid(alpha=.25)

plt.tight_layout()
plt.savefig(OUT_PNG, dpi=150)

print("partA", res["partA"])
print("partB spread", res["partB"]["spread"], "random_min", res["partB"]["random_min_spread"])
print("partB rows", [(r["j"], r["nonneg"], r["chain"], round(r["logH"], 2)) for r in res["partB"]["rows"]])
for kk, vv in thr.items():
    print("eps", kk, "sharp %.3e  old %.3e" % (vv["sharp"], vv["old"]))
print("wrote", OUT_JSON, OUT_PNG)