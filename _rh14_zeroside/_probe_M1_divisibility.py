#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
M1 第 3 条探针：整除线性累积 vs 素数侧主项  —— 2026-12-05

第 3 条（35 号 §7.5）：
    每步提升使整除指数 +1，且素数侧主项仍是 a log a；
    若变成 2a log a，就退回缺陷 (D3)。

本探针把这条链的"两本账"放到一起对：
    大小帐  S1(a) = sum_{j<=a} log j = log a!            （范数侧，第 4 条）
    素数帐  S2(a) = sum_{p^k <= a} floor(a/p^k) * log p   （整除指数侧，第 3 条）

关键恒等式（Legendre）：v_p(a!) = sum_{k>=1} floor(a/p^k)，于是
    S1(a) = sum_p v_p(a!) log p = S2(a)     对每个整数 a 精确成立，不是渐近。

由此：
    * 每步 +1  ⇔  v_p(a!) - v_p((a-1)!) = v_p(a)   （只在 p | a 时 +1）
    * 主项 a log a ⇔ sum_{p<=a} (a/p) log p ~ a log a  ⇔ sum_{p<=a} log p / p = log a + O(1)
      （Mertens，1874；只要 psi(x) = O(x) 就够，不用 PNT，更不用 RH）
    * 2a log a 只可能来自"范数算一次、素因子再算一次"的双重记账 —— 这正是 D3

输出的判据：S2/(a log a) -> 1 还是 -> 2。二者相差整整一个因子 2，不需要精细统计。
"""
import json
import math
import os
from math import log, lgamma, sqrt

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
A_MAX = 1_000_000


def primes_upto(n):
    sieve = np.ones(n + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, int(sqrt(n)) + 1):
        if sieve[i]:
            sieve[i * i:: i] = False
    return np.nonzero(sieve)[0]


def S_prime_side(a, ps):
    """S2(a) = sum_{p^k<=a} floor(a/p^k) log p ，用 fsum 求和"""
    terms = []
    for p in ps:
        if p > a:
            break
        q = p
        while q <= a:
            terms.append((a // q) * log(p))
            q *= p
    return math.fsum(terms)


def S_prime_split(a, ps):
    """拆成 k=1（真素数）与 k>=2（素幂）两部分"""
    t1, t2 = [], []
    for p in ps:
        if p > a:
            break
        t1.append((a // p) * log(p))
        q = p * p
        while q <= a:
            t2.append((a // q) * log(p))
            q *= p
    return math.fsum(t1), math.fsum(t2)


def vp_factorial(a, p):
    s, q = 0, p
    while q <= a:
        s += a // q
        q *= p
    return s


def main():
    ps = primes_upto(A_MAX)
    rows = []
    for a in (10, 10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
        S1 = lgamma(a + 1)
        S2 = S_prime_side(a, ps)
        t1, t2 = S_prime_split(a, ps)
        rows.append(
            {
                "a": a,
                "S1_size": S1,
                "S2_prime": S2,
                "S1_minus_S2": S1 - S2,
                "rel_diff": (S1 - S2) / S1,
                "S2_over_a_loga": S2 / (a * log(a)),
                "double_model_over_a_loga": 2.0 * S1 / (a * log(a)),
                "k1_part": t1,
                "k_ge2_part": t2,
                "k1_over_S2": t1 / S2,
            }
        )

    # 每步 +1 的检验：v_p(a!) - v_p((a-1)!) 是否恰为 v_p(a)
    step_check = []
    for a in (12, 97, 10000, 999983):
        for p in (2, 3, 5, 7):
            inc = vp_factorial(a, p) - vp_factorial(a - 1, p)
            vp_a = 0
            t = a
            while t % p == 0:
                vp_a += 1
                t //= p
            step_check.append({"a": a, "p": p, "increment": inc, "v_p(a)": vp_a, "ok": inc == vp_a})

    # Mertens 侧：sum_{p<=a} log p / p 与 log a 的差（有界即够）
    mert = []
    for a in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
        s = math.fsum(log(p) / p for p in ps if p <= a)
        mert.append({"a": a, "sum_logp_over_p": s, "log_a": log(a), "diff": s - log(a)})

    result = {
        "identity": "S1(a) = sum log j = sum_p v_p(a!) log p = S2(a)  (Legendre, exact)",
        "A_MAX": A_MAX,
        "table": rows,
        "step_increment_check": step_check,
        "mertens": mert,
    }

    path_json = os.path.join(OUT_DIR, "_probe_M1_divisibility.json")
    with open(path_json, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print("=" * 84)
    print("M1 第 3 条探针：整除线性累积 / 素数侧主项   (A_MAX=%d)" % A_MAX)
    print("=" * 84)

    print("\n[1] 两本账对平：S1(范数) 与 S2(整除指数) 是否逐点相等")
    print("   %9s %16s %16s %12s %10s" % ("a", "S1=log a!", "S2=sum floor(a/p^k)log p", "S1-S2", "相对差"))
    for r in rows:
        print("   %9d %16.6f %16.6f %12.3e %10.2e" %
              (r["a"], r["S1_size"], r["S2_prime"], r["S1_minus_S2"], r["rel_diff"]))

    print("\n[2] 主项系数：S2/(a log a)，对照 D3 双重记账模型 2S1/(a log a)")
    print("   %9s %14s %18s %10s" % ("a", "S2/(a log a)", "2S1/(a log a)", "k=1 占比"))
    for r in rows:
        print("   %9d %14.6f %18.6f %10.5f" %
              (r["a"], r["S2_over_a_loga"], r["double_model_over_a_loga"], r["k1_over_S2"]))

    print("\n[3] 每步 +1：v_p(a!) - v_p((a-1)!) 是否等于 v_p(a)")
    bad = [r for r in step_check if not r["ok"]]
    print("   检验 %d 组（a=12,97,10000,999983；p=2,3,5,7），不符 %d 组" % (len(step_check), len(bad)))
    for r in bad[:5]:
        print("   FAIL a=%d p=%d inc=%d v_p(a)=%d" % (r["a"], r["p"], r["increment"], r["v_p(a)"]))

    print("\n[4] Mertens 侧：sum_{p<=a} log p / p - log a 是否有界")
    print("   %9s %18s %10s %10s" % ("a", "sum log p/p", "log a", "差"))
    for r in mert:
        print("   %9d %18.6f %10.6f %10.5f" % (r["a"], r["sum_logp_over_p"], r["log_a"], r["diff"]))

    # ---------- 作图 ----------
    a_arr = np.array([r["a"] for r in rows], dtype=float)
    s2 = np.array([r["S2_over_a_loga"] for r in rows], dtype=float)
    db = np.array([r["double_model_over_a_loga"] for r in rows], dtype=float)

    fig, ax = plt.subplots(1, 2, figsize=(12.5, 4.8), dpi=140)

    ax[0].semilogx(a_arr, s2, "o-", color="#1f4e79", label=r"$S_2/(a\log a)$  (prime side)")
    ax[0].semilogx(a_arr, db, "s--", color="#c00000", label=r"$2S_1/(a\log a)$  (D3 double count)")
    ax[0].axhline(1.0, color="#2e7d32", lw=1.2, ls=":")
    ax[0].axhline(2.0, color="#7b1fa2", lw=1.2, ls=":")
    ax[0].set_xlabel("a")
    ax[0].set_ylabel("coefficient of a log a")
    ax[0].set_ylim(0.7, 2.15)
    ax[0].set_title("prime side carries a log a, not 2a log a")
    ax[0].legend(fontsize=9)
    ax[0].grid(alpha=0.3, which="both")

    ax[1].semilogx(a_arr, np.array([1.0 - r["S2_over_a_loga"] for r in rows]), "o-",
                   color="#1f4e79", label=r"$1-S_2/(a\log a)$")
    ax[1].semilogx(a_arr, 1.0 / np.log(a_arr), "--", color="#c00000", label=r"$1/\log a$  (the $-a$ term)")
    ax[1].set_xlabel("a")
    ax[1].set_ylabel("relative deficit")
    ax[1].set_title(r"deficit is exactly the $-a$ term, not a second $\log$")
    ax[1].legend(fontsize=9)
    ax[1].grid(alpha=0.3, which="both")

    fig.tight_layout()
    path_png = os.path.join(OUT_DIR, "_probe_M1_divisibility.png")
    fig.savefig(path_png)
    plt.close(fig)

    print("\n[5] 产物")
    print("   JSON: " + path_json)
    print("   PNG : " + path_png)


if __name__ == "__main__":
    main()