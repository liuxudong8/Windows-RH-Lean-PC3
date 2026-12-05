#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
M1 对象层探针 1：eta 塔 vs theta 塔，谁把 a log a 变成 2a log a  —— 2026-12-05

问题（35 号 §7.5 第 3 条的对象层版本）：
    要找一条链，第 j 步的"阿基米德参数"随 j 一次增长（alpha=1），
    这样累计 log 成本 = sum alpha log j = alpha log a!，alpha=1 给 a log a，
    alpha=2 直接给 2a log a，即 (D3)。

判据（本探针用的定义，写死在这里）：
    对一个用 tau -> j*tau 代换造出来的步长对象，看它的 q-阶（cusp order）对 j 的幂次
        q-order ~ j^alpha   =>   log 成本 ~ alpha * log j
    alpha 是可精确算的，不是估的：q-阶就是 q 展开的首项指数。

四个候选步长对象：
    eta(j*tau)   : eta 的 q-阶 1/24，代换后 j/24        -> alpha = 1
    theta_{jZ}   : sum_n e^{pi i j^2 n^2 tau}，首项 j^2/2 -> alpha = 2   <- D3
    E2(j*tau)    : 首项 1，代换后 q^j                    -> alpha = 1
    Delta(j*tau) : 首项 1，代换后 q^j                    -> alpha = 1

另外两件必须一起算的硬事实：
    (a) theta_{jZ} 的周期是 2/j^2（数值验证），所以"层级"随 j^2 走 —— 几何放大的另一面
    (b) eta 塔 prod_{j<=a} eta(j tau) 是否真是模形式：Ligozat 同余条件，a 只能取稀疏子集
"""
import json
import math
import cmath
import os
from math import log, pi, lcm

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT_DIR = os.path.dirname(os.path.abspath(__file__))


# ---------- 1. q-阶与 alpha ----------
def q_order(obj, j):
    if obj == "eta":
        return j / 24.0
    if obj == "theta":
        return j * j / 2.0
    if obj in ("E2", "Delta"):
        return float(j)
    raise ValueError(obj)


def fit_alpha(obj, js):
    xs = np.log(np.array(js, dtype=float))
    ys = np.log(np.array([q_order(obj, j) for j in js], dtype=float))
    A = np.vstack([np.ones_like(xs), xs]).T
    coef, *_ = np.linalg.lstsq(A, ys, rcond=None)
    return float(coef[1]), float(coef[0])  # slope, intercept


# ---------- 2. theta 的周期 2/j^2 数值验证 ----------
def theta_lattice(j, tau, N=60):
    s = 0.0
    for n in range(-N, N + 1):
        s += cmath.exp(1j * pi * (j * j) * (n * n) * tau)
    return s


def theta_period_check(js, tau0=0.35 + 1.9j):
    out = []
    for j in js:
        T = 2.0 / (j * j)
        a = theta_lattice(j, tau0)
        b = theta_lattice(j, tau0 + T)
        out.append({"j": j, "period": T, "abs_diff": abs(a - b), "abs_value": abs(a)})
    return out


# ---------- 3. 层级增长 ----------
def level_table(amax):
    rows = []
    L = 1
    for a in range(1, amax + 1):
        L = lcm(L, a)
        if a in (1, 2, 3, 5, 10, 50, 100, 500, 1000, 10000):
            rows.append({"a": a, "lcm_1_a": L, "log_lcm": log(L)})
    return rows


# ---------- 4. Ligozat 同余 ----------
def factorial_is_square(a):
    """a! 是否为完全平方：看每个素因子指数奇偶"""
    exps = {}
    for n in range(2, a + 1):
        m, p = n, 2
        while p * p <= m:
            while m % p == 0:
                exps[p] = exps.get(p, 0) + 1
                m //= p
            p += 1
        if m > 1:
            exps[m] = exps.get(m, 0) + 1
    return all(v % 2 == 0 for v in exps.values())


def ligozat(amax=300):
    rows = []
    L = 1
    cum = 0            # 1+2+...+a = a(a+1)/2
    sum_N_over = 0.0   # sum N/j ，N 会变，需重算
    for a in range(1, amax + 1):
        L = lcm(L, a)
        cum += a
        c1 = cum % 24
        c2 = sum(L // j for j in range(1, a + 1)) % 24
        ok = (c1 == 0 and c2 == 0)
        rows.append({"a": a, "c1": c1, "c2": c2, "ok": ok})
    return rows


def main():
    js = [10, 50, 100, 500, 1000, 5000, 10000]
    alpha = {}
    for obj in ("eta", "theta", "E2", "Delta"):
        s, b = fit_alpha(obj, js)
        alpha[obj] = {"alpha": s, "intercept": b}

    per = theta_period_check([1, 2, 3, 5, 10])

    lev = level_table(10000)

    lig = ligozat(300)
    good = [r["a"] for r in lig if r["ok"]]
    squares = [a for a in range(1, 25) if factorial_is_square(a)]

    result = {
        "criterion": "alpha = d log(q-order)/d log(j); tower cost = alpha * log(a!)",
        "alpha": alpha,
        "theta_period_check": per,
        "level": lev,
        "ligozat_ok_a_le_300": good,
        "ligozat_density": len(good) / 300.0,
        "factorial_square_a_le_24": squares,
    }

    path_json = os.path.join(OUT_DIR, "_probe_M1_etatower.json")
    with open(path_json, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print("=" * 84)
    print("M1 对象层探针 1：eta 塔 vs theta 塔（alpha = q-阶对 j 的幂次）")
    print("=" * 84)

    print("\n[1] 四个候选步长对象的 alpha")
    print("   %-8s %10s %12s %14s" % ("object", "alpha_fit", "alpha_exact", "塔成本"))
    exact = {"eta": 1.0, "theta": 2.0, "E2": 1.0, "Delta": 1.0}
    for obj, r in alpha.items():
        cost = "a log a" if abs(r["alpha"] - 1) < 1e-6 else "2a log a  (D3)"
        print("   %-8s %10.6f %12.1f %14s" % (obj, r["alpha"], exact[obj], cost))

    print("\n[2] theta_{jZ} 周期 = 2/j^2 的数值验证（tau0 = 0.35+1.9i）")
    print("   %4s %14s %14s %14s" % ("j", "周期", "|f|", "|f(tau+T)-f(tau)|"))
    for r in per:
        print("   %4d %14.6e %14.6f %14.3e" % (r["j"], r["period"], r["abs_value"], r["abs_diff"]))

    print("\n[3] 层级增长：lcm(1..a)  vs  (a!)^2")
    print("   %8s %26s %12s %12s" % ("a", "lcm(1..a)", "log lcm", "2 log a!"))
    for r in lev:
        print("   %8d %26d %12.4f %12.4f" %
              (r["a"], r["lcm_1_a"], r["log_lcm"], 2 * math.lgamma(r["a"] + 1)))

    print("\n[4] eta 塔是否是模形式：Ligozat 同余（a<=300）")
    print("   满足 sum j = 0 (mod 24) 且 sum lcm/j = 0 (mod 24) 的 a：%d 个，密度 %.3f"
          % (len(good), len(good) / 300.0))
    print("   前 20 个：" + ", ".join(str(x) for x in good[:20]))
    print("   a! 为完全平方的 a（a<=24）：" + ", ".join(str(x) for x in squares))
    print("   （前者是 eta 商成形式的条件；后者是同余条件里那条平方条件）")

    # ---------- 图 ----------
    fig, ax = plt.subplots(1, 2, figsize=(12.6, 4.8), dpi=140)

    jj = np.array([1, 2, 5, 10, 20, 50, 100, 200, 500, 1000], dtype=float)
    for obj, color, lab in (("eta", "#1f4e79", r"$\eta(j\tau)$: $j/24$"),
                            ("theta", "#c00000", r"$\theta_{j\mathbb{Z}}$: $j^2/2$"),
                            ("E2", "#2e7d32", r"$E_2(j\tau)$: $j$")):
        ax[0].loglog(jj, [q_order(obj, j) for j in jj], "o-", color=color, label=lab, ms=4)
    ax[0].set_xlabel("j")
    ax[0].set_ylabel("q-order (cusp order)")
    ax[0].set_title(r"slope 1 vs slope 2 decides $\kappa$")
    ax[0].legend(fontsize=9)
    ax[0].grid(alpha=0.3, which="both")

    aa = np.array([r["a"] for r in lev], dtype=float)
    ax[1].semilogy(aa, [r["log_lcm"] for r in lev], "o-", color="#1f4e79",
                   label=r"$\log\,\mathrm{lcm}(1..a)$")
    ax[1].semilogy(aa, [2 * math.lgamma(r["a"] + 1) for r in lev], "s--", color="#c00000",
                   label=r"$2\log a!$")
    ax[1].set_xlabel("a")
    ax[1].set_ylabel("log level")
    ax[1].set_title("eta tower: level ~ $e^{a}$;  theta tower: level ~ $(a!)^2$")
    ax[1].legend(fontsize=9)
    ax[1].grid(alpha=0.3, which="both")

    fig.tight_layout()
    path_png = os.path.join(OUT_DIR, "_probe_M1_etatower.png")
    fig.savefig(path_png)
    plt.close(fig)

    print("\n[5] 产物")
    print("   JSON: " + path_json)
    print("   PNG : " + path_png)


if __name__ == "__main__":
    main()