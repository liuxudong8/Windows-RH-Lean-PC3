# -*- coding: utf-8 -*-
"""
_probe_47_phase.py
验算 46 号遗留的"未核"项：
  把 G 写成 sum_rho fhat(rho) 再平方，+1 是否正好落在 fhat(rho) 的相位上？

记号（全部实变量，配对 gamma <-> -gamma）：
  fhat(rho) = -x^rho/rho ,  rho = 1/2 + i*gamma
  theta_g   = gamma*log(x) - arctan(2*gamma)
  G(x) = 2*sqrt(x) * sum_{gamma>0} cos(theta_g)/sqrt(1/4+gamma^2) + log(2pi) + (1/2)log(1-x^-2)

三个量：
  A(x) = 2*sqrt(x) * sum cos(theta_g)/sqrt(1/4+gamma^2)      <- 和的模（有符号）
  Q(x) = 2*x       * sum 1/(1/4+gamma^2)                     <- 平方和 sum|fhat|^2
  L(x) = 2*sqrt(x) * sum 1/sqrt(1/4+gamma^2)                 <- 全相干上界 sum|fhat|

判据：
  |A|/sqrt(Q) ~ 1        -> 相位随机，平方化拿不到间隙
  |A|/sqrt(Q) ~ sqrt(N)  -> 全相干，+1 真落在相位上
恒等式：sum_rho 1/|rho|^2 = 2 + gamma_EM - log(4pi) = 0.0461906...
"""

import json
import os
import sys
import time

import mpmath as mp
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

mp.mp.dps = 30

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
N_ZEROS = 500


def sieve_lambda(nmax):
    """返回 Lam 的前缀和数组 psi[0..nmax]（psi(x)=sum_{n<=x} Lambda(n)）。"""
    lam = np.zeros(nmax + 1, dtype=np.float64)
    is_comp = np.zeros(nmax + 1, dtype=bool)
    primes = []
    for i in range(2, nmax + 1):
        if not is_comp[i]:
            primes.append(i)
            lam[i] = np.log(i)
            if i * i <= nmax:
                for j in range(i * i, nmax + 1, i):
                    is_comp[j] = True
    # 素数幂
    for p in primes:
        pk = p * p
        while pk <= nmax:
            lam[pk] = np.log(p)
            pk *= p
    return np.cumsum(lam)


def main():
    t0 = time.time()

    cache = os.path.join(OUT_DIR, "_probe_47_gammas.json")
    if os.path.exists(cache):
        with open(cache, "r", encoding="utf-8") as f:
            gammas = [mp.mpf(s) for s in json.load(f)][:N_ZEROS]
        print("[1] 从缓存读入 %d 个零点" % len(gammas), flush=True)
    else:
        print("[1] 取 zeta 零点 gamma_1..gamma_%d ..." % N_ZEROS, flush=True)
        gammas = []
        for n in range(1, N_ZEROS + 1):
            z = mp.zetazero(n)
            gammas.append(mp.im(z))
            if n % 100 == 0:
                print("    n=%d  gamma=%.6f  (%.1fs)" % (n, float(gammas[-1]), time.time() - t0), flush=True)
        with open(cache, "w", encoding="utf-8") as f:
            json.dump([mp.nstr(g, 30) for g in gammas], f)
    Tmax = float(gammas[-1])
    print("    gamma_max = %.6f  (T=%.1f)" % (Tmax, Tmax), flush=True)

    # ---------------- 恒等式：sum_rho 1/|rho|^2 ----------------
    c0_exact = 2 + float(mp.euler) - float(mp.log(4 * mp.pi))
    partial = []
    acc = mp.mpf(0)
    for g in gammas:
        acc += 2 / (mp.mpf(1) / 4 + g * g)
        partial.append(float(acc))
    c0_partial = partial[-1]
    print("\n[2] sum_rho 1/|rho|^2 = 2+gamma_EM-log(4pi)")
    print("    闭式      : %.10f" % c0_exact)
    print("    N=%d 截断 : %.10f   (差 %.3e)" % (N_ZEROS, c0_partial, c0_partial - c0_exact))

    # ---------------- 相位比：|A|/sqrt(Q) ----------------
    print("\n[3] 相位比 R(x) = |A(x)| / sqrt(Q(x))", flush=True)
    xs = [50, 80, 120, 180, 260, 380, 550, 800, 1200, 1800, 2600, 3800,
          5500, 8000, 12000, 20000, 32000, 50000]
    rows = []
    for xv in xs:
        x = mp.mpf(xv)
        lx = mp.log(x)
        sx = mp.mpf(0)
        qx = mp.mpf(0)
        lxsum = mp.mpf(0)
        for g in gammas:
            w = 1 / mp.sqrt(mp.mpf(1) / 4 + g * g)
            sx += mp.cos(g * lx - mp.atan(2 * g)) * w
            qx += w * w
            lxsum += w
        A = 2 * mp.sqrt(x) * sx
        Q = 2 * x * qx
        L = 2 * mp.sqrt(x) * lxsum
        ratio = abs(A) / mp.sqrt(Q)
        coh = abs(A) / L
        rows.append({"x": xv, "A": float(A), "sqrtQ": float(mp.sqrt(Q)),
                     "L": float(L), "ratio": float(ratio), "coh": float(coh)})
        print("    x=%-7d A=%12.5f sqrtQ=%9.5f sum|f|=%10.5f  R=%.4f  coh=%.4f"
              % (xv, float(A), float(mp.sqrt(Q)), float(L), float(ratio), float(coh)), flush=True)

    # ---------------- |G|^2 vs Q ----------------
    print("\n[4] 与真实 psi(x)-x 对照（截断误差 O(x log^2 T / T) 已计入可用区间）", flush=True)
    psi = sieve_lambda(200000)
    check = []
    for xv in xs:
        if xv > 200000:
            continue
        xf = xv
        G_true = float(psi[xf]) - xf          # psi(x) - x
        row = next(r for r in rows if r["x"] == xv)
        A = row["A"]
        # G = psi - x = -A - log(2pi) - (1/2)log(1 - x^-2)
        corr = -A - float(mp.log(2 * mp.pi)) - 0.5 * float(mp.log(1 - 1.0 / xf ** 2))
        check.append({"x": xv, "G_true": G_true, "G_from_zeros": corr,
                      "err": corr - G_true, "G2": G_true ** 2,
                      "A2": A ** 2, "c0x": c0_exact * xf,
                      "G2_over_c0x": G_true ** 2 / (c0_exact * xf)})
        print("    x=%-7d G_true=%9.4f  G_zeros=%9.4f  err=%8.4f | G^2=%10.3f  A^2=%10.3f c0*x=%9.3f  G^2/(c0x)=%6.3f"
              % (xv, G_true, corr, corr - G_true, G_true ** 2, A ** 2, c0_exact * xf,
                 G_true ** 2 / (c0_exact * xf)), flush=True)

    # ---------------- 随截断 T 的漂移（固定 x） ----------------
    print("\n[5] 固定 x 下，随截断个数 M 的漂移（x=1000）", flush=True)
    xfix = mp.mpf(1000)
    lx = mp.log(xfix)
    drift = []
    for M in [20, 40, 80, 160, 250, 350, 500]:
        sx = mp.mpf(0)
        qx = mp.mpf(0)
        lxs = mp.mpf(0)
        for g in gammas[:M]:
            w = 1 / mp.sqrt(mp.mpf(1) / 4 + g * g)
            sx += mp.cos(g * lx - mp.atan(2 * g)) * w
            qx += w * w
            lxs += w
        A = 2 * mp.sqrt(xfix) * sx
        Q = 2 * xfix * qx
        L = 2 * mp.sqrt(xfix) * lxs
        drift.append({"M": M, "T": float(gammas[M - 1]), "A": float(A),
                      "ratio": float(abs(A) / mp.sqrt(Q)), "coh": float(abs(A) / L)})
        print("    M=%-4d T=%8.3f  A=%10.5f  sqrtQ=%8.5f  R=%.4f  coh=%.4f"
              % (M, float(gammas[M - 1]), float(A), float(mp.sqrt(Q)),
                 float(abs(A) / mp.sqrt(Q)), float(abs(A) / L)), flush=True)

    # ---------------- 出图 ----------------
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))

    ax = axes[0]
    ax.plot(range(1, len(partial) + 1), partial, lw=1.2, label="partial sum")
    ax.axhline(c0_exact, color="crimson", ls="--", lw=1.2,
               label=r"$2+\gamma_{EM}-\log 4\pi=%.6f$" % c0_exact)
    ax.set_xlabel(r"number of zeros $\gamma_n$ used")
    ax.set_ylabel(r"$\sum 1/|\rho|^2$")
    ax.set_title(r"$\sum_\rho|\hat f(\rho)|^2=c_0\,x$ with $c_0\approx0.0462$")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

    ax = axes[1]
    ax.semilogx([r["x"] for r in rows], [r["ratio"] for r in rows], "o-", lw=1.2,
                label=r"$|A|/\sqrt{Q}$")
    ax.semilogx([r["x"] for r in rows], [r["coh"] for r in rows], "s-", lw=1.2,
                label=r"$|A|/\sum|\hat f|$")
    ax.axhline(1.0, color="crimson", ls="--", lw=1.0, label="random phase")
    ax.set_xlabel("x")
    ax.set_ylabel("ratio")
    ax.set_title("phase coherence (N=%d)" % N_ZEROS)
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

    fig.tight_layout()
    png = os.path.join(OUT_DIR, "_probe_47_phase.png")
    fig.savefig(png, dpi=150)
    plt.close(fig)

    out = {"N_zeros": N_ZEROS, "gamma_max": Tmax, "c0_exact": c0_exact,
           "c0_partial": c0_partial, "rows": rows, "check": check,
           "drift": drift, "png": png}
    with open(os.path.join(OUT_DIR, "_probe_47_phase.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)

    print("\n[6] 汇总")
    print("    c0(闭式)          = %.10f" % c0_exact)
    print("    c0(N=%d 截断)    = %.10f" % (N_ZEROS, c0_partial))
    rr = [r["ratio"] for r in rows]
    cc = [r["coh"] for r in rows]
    print("    |A|/sqrt(Q)  min/med/max = %.3f / %.3f / %.3f"
          % (min(rr), float(np.median(rr)), max(rr)))
    print("    |A|/sum|f|   min/med/max = %.4f / %.4f / %.4f"
          % (min(cc), float(np.median(cc)), max(cc)))
    print("    sqrt(N)      = %.2f   %s" % (np.sqrt(N_ZEROS), png))
    print("    用时 %.1fs" % (time.time() - t0))


if __name__ == "__main__":
    main()