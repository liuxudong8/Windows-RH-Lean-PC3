# -*- coding: utf-8 -*-
"""BCHB 定 K 的谱层完成版：η 与 κ 实数化
正确对接 LC.2：c = c_main + 交叉修正，交叉修正 = 2∫dF(α)K(α)dα（|V_Kψ|² 的 2Re 项）
K(α)=|M_eff(α;θ)|²（Q=1 最简 Levinson + mollifier 素数因子，route2m 口径）
同口径：c_main(θ)=∫[F_zz(α)+F_ll(α)]K(α)dα（route2m 的 2π/(Tλ) 归一谱）
推进 = η_cross/(R·c_main)，R=1.3
"""
import numpy as np, json
BASE = r"C:\Users\shtcl\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.sessions\38447505362182914\agents\m_0cwRdl91bFs\tmp_word_scatter"
r = json.load(open(BASE + r"\route2m.json", encoding="utf-8"))
AL = np.array(r["AL"]); dF = np.array(r["dF"]); F_zz = np.array(r["F_zz"]); F_ll = np.array(r["F_ll"])
T = 6e5; lam = np.log(T)

def sieve_primes(n):
    s = np.ones(n+1, dtype=bool); s[:2] = False
    for i in range(2, int(n**0.5)+1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]

def M_eff(alpha_grid, theta):
    y = int(T**theta)
    ps = sieve_primes(max(y, 3)).astype(np.float64)
    ps = ps[ps <= y]
    mu = np.ones_like(ps, dtype=float)
    for p in ps:
        sq = p*p
        if sq > y: break
        for i in range(len(ps)):
            if ps[i] % sq == 0: mu[i] = 0
    for p in ps:
        if p*p > y: break
        for i in range(len(ps)):
            if mu[i] != 0 and ps[i] % p == 0: mu[i] = -mu[i]
    wgt = mu/ps**0.5*(1.0 - np.log(ps)/(theta*lam))
    out = np.zeros_like(alpha_grid, dtype=complex)
    for j, a in enumerate(alpha_grid):
        out[j] = np.sum(wgt*ps**(-1j*a*lam/2))
    return out

print("θ    η_cross=2∫dF·K   c_main=∫(F_zz+F_ll)K   η/c_main   推进=η/(1.3·c_main)   θ_K=0.874957+推进")
for th in [0.1, 0.2, 0.3, 0.4, 0.45, 0.5, 0.55]:
    K = np.abs(M_eff(AL, th))**2
    eta_cross = 2.0*float(np.trapezoid(dF*K, AL))
    c_main = float(np.trapezoid((F_zz+F_ll)*K, AL))
    ratio = eta_cross/max(c_main, 1e-12)
    push = ratio/1.3
    thK = 0.874957 + push
    print("θ=%.2f  %+9.5f   %9.4f   %+8.3f%%   %6.3f%%   %.4f"
          % (th, eta_cross, c_main, ratio*100, push*100, thK))

# 一致性对照：不带 2×（旧 route2m η 口径）与 BCHB 逐点（η/c_tot≈6%）
print()
print("对照（不带 2× 的 route2m 原 η/∫(F_zz+F_ll)K）：")
for th in [0.4, 0.5, 0.55]:
    K = np.abs(M_eff(AL, th))**2
    eta1 = float(np.trapezoid(dF*K, AL))
    c1 = float(np.trapezoid((F_zz+F_ll)*K, AL))
    print("  θ=%.2f  η/∫(F_zz+F_ll)K=%+.3f%%" % (th, eta1/max(c1,1e-12)*100))
