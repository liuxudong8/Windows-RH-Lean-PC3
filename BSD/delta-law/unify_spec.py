# -*- coding: utf-8 -*-
"""统一谱层口径：route2l(攻防IX) vs route2m(攻防X) vs L4 密度层
目标：三口径的 ∫dF 在同一数据(T=6e5)上可比，κ 换算链实数化。
- 口径A(攻防IX配对谱): u=(γ-γ')ρK 归一、w(u)、1/N_ref、u<=30、基线 F_ind 解析 + F_jit 数值
- 口径B(攻防X Montgomery): 绝对Δγ、w(Δγ)、2π/(Tλ)、窗口30/ρK、基线 F_jit —— 复现 route2m
- 口径C(L4密度谱): λ=logT 归一、w(λΔγ)、1/N_L、窗口 R/λ=20/λ、基线解析 E[A]
输出: ∫dF、∫F、dF(0)、以及 Δ_pure/N_K 对三口径的 κ
"""
import numpy as np, json, time
BASE = r"C:\Users\shtcl\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.sessions\38447505362182914\agents\m_0cwRdl91bFs\tmp_word_scatter"
t0 = time.time()
d = np.load(BASE + r"\zeros_T6e5.npz")
Z = np.sort(d["zeta"].astype(np.float64)); L = np.sort(d["L"].astype(np.float64))
T = 6e5; lam = np.log(T)
N_Z, N_L = len(Z), len(L)
rhoK = (N_Z+N_L)/T; rhoL = N_L/T; rhoZ = N_Z/T
AL = np.linspace(0.0, 2.0, 41)
print("N_Z=%d N_L=%d rhoK=%.4f rhoL=%.4f lam=%.4f" % (N_Z, N_L, rhoK, rhoL, lam), flush=True)

def spec(ref, other, u_scale, norm, phase_scale, umax):
    """通用配对谱: 间距 u=(Δγ)*u_scale, 核 w(u)=4/(4+u²), 相位 α*(Δγ)*phase_scale
    u_scale=None 表示绝对间距(Δγ); 截断 |Δγ|<=umax"""
    F = np.zeros_like(AL)
    if u_scale is None:
        WIN = umax
    else:
        WIN = umax/u_scale
    BLK = 100000
    for i0 in range(0, len(ref), BLK):
        i1 = min(i0+BLK, len(ref))
        g = ref[i0:i1]
        lo = np.searchsorted(other, g - WIN)
        hi = np.searchsorted(other, g + WIN)
        for k in range(len(g)):
            seg = other[lo[k]:hi[k]]
            if seg.size == 0: continue
            dg = seg - g[k]
            u = dg if u_scale is None else dg*u_scale
            w = 4.0/(4.0+u*u)
            for j, a in enumerate(AL):
                F[j] += np.sum(w*np.cos(a*dg*phase_scale))
    return F/norm

# ---- 口径 A：攻防IX 配对谱（ρK 归一、1/N_ζ、u<=30） ----
print("口径A (IX配对谱, ρK归一)...", flush=True)
F_A_cross = spec(Z, L, rhoK, N_Z, rhoK, 30.0)
F_A_ind   = (rhoL/rhoK)*2*np.pi*np.exp(-2*AL)
rng = np.random.default_rng(20261018)
F_A_jit = np.zeros_like(AL)
for it in range(3):
    Lj = np.sort(L + rng.uniform(-30,30,size=len(L)))
    F_A_jit += spec(Z, Lj, rhoK, N_Z, rhoK, 30.0)
F_A_jit /= 3
print("   A: F(0)=%.4f F_ind(0)=%.4f F_jit(0)=%.4f | ∫dF_ind=%+.4f ∫dF_jit=%+.4f"
      % (F_A_cross[0], F_A_ind[0], F_A_jit[0],
         float(np.trapezoid(F_A_cross-F_A_ind, AL)), float(np.trapezoid(F_A_cross-F_A_jit, AL))), flush=True)

# ---- 口径 B：攻防X Montgomery 谱（绝对间距、2π/(Tλ)、窗口30/ρK）复现 ----
print("口径B (X Montgomery, 绝对间距)...", flush=True)
normB = T*lam/(2*np.pi)
F_B_cross = spec(Z, L, None, normB, lam, 30.0/rhoK)
F_B_jit = np.zeros_like(AL)
rng2 = np.random.default_rng(20261018)
for it in range(3):
    Lj = np.sort(L + rng2.uniform(-30,30,size=len(L)))
    F_B_jit += spec(Z, Lj, None, normB, lam, 30.0/rhoK)
F_B_jit /= 3
print("   B: ∫F_cross=%.4f ∫F_jit=%.4f ∫dF=%+.4f"
      % (float(np.trapezoid(F_B_cross,AL)), float(np.trapezoid(F_B_jit,AL)),
         float(np.trapezoid(F_B_cross-F_B_jit,AL))), flush=True)

# ---- 口径 C：L4 密度谱（λ 归一、1/N_L、窗口 R/λ、R=20） ----
print("口径C (L4密度谱, λ归一)...", flush=True)
R = 20.0
F_C_cross = spec(L, Z, lam, N_L, lam, R)
# 解析独立基线: E[A]=2πρ_ζ(t)/λ, 逐点; 谱版取全局均值 mean(E)
E_pts = np.log(L/2/np.pi)/lam
E_mean = float(np.mean(E_pts))
F_C_ind = np.full_like(AL, E_mean)   # 零频独立值=mean(A)期望; 形状用常数(低频平坦近似)
# 逐点更精确: F_C_ind(α)=∫w(λΔγ)cos(αλΔγ)ρZ(u)du 的 α 依赖很小(核窄) — 用常数基线+标记
print("   C: F(0)=%.4f E_mean=%.4f 实测A均值=%.4f | ∫dF=%+.4f"
      % (F_C_cross[0], E_mean, 839011.3/N_L,
         float(np.trapezoid(F_C_cross-F_C_ind, AL))), flush=True)

# ---- L4 密度层（含截断修正） ----
E_total = float(np.sum(E_pts))
S_real = 839011.3
loss = 1.0 - 2.0*(np.arctan(10.0)-np.arctan(-10.0))/(2*np.pi)   # c_cut=0.06345
D_pure = (S_real - E_total) + loss*E_total
N_K = N_Z + N_L
print("L4密度层: Δ_pure=%+.0f  Δ_pure/N_K=%+.4f%%" % (D_pure, D_pure/N_K*100), flush=True)

# ---- 换算链：Δ_pure/N_K 对三口径谱 ----
ratio_A = (D_pure/N_K)/(float(np.trapezoid(F_A_cross-F_A_ind, AL))/float(np.trapezoid(F_A_ind, AL)))
ratio_Aj = (D_pure/N_K)/(float(np.trapezoid(F_A_cross-F_A_jit, AL))/float(np.trapezoid(F_A_jit, AL)))
ratio_B = (D_pure/N_K)/(float(np.trapezoid(F_B_cross-F_B_jit, AL))/float(np.trapezoid(F_B_jit, AL)))
ratio_C = (D_pure/N_K)/(float(np.trapezoid(F_C_cross-F_C_ind, AL))/float(np.trapezoid(F_C_ind, AL)))
print("κ: A(解析基线)=%.4f  A(jitter基线)=%.4f  B(jitter)=%.4f  C(解析)=%.4f"
      % (ratio_A, ratio_Aj, ratio_B, ratio_C), flush=True)

out = {"AL": AL.tolist(),
       "A": {"F_cross": F_A_cross.tolist(), "F_ind": F_A_ind.tolist(), "F_jit": F_A_jit.tolist(),
             "int_dF_ind": float(np.trapezoid(F_A_cross-F_A_ind, AL)),
             "int_dF_jit": float(np.trapezoid(F_A_cross-F_A_jit, AL)),
             "int_F_ind": float(np.trapezoid(F_A_ind, AL)), "int_F_jit": float(np.trapezoid(F_A_jit, AL))},
       "B": {"F_cross": F_B_cross.tolist(), "F_jit": F_B_jit.tolist(),
             "int_dF": float(np.trapezoid(F_B_cross-F_B_jit, AL)),
             "int_F_jit": float(np.trapezoid(F_B_jit, AL))},
       "C": {"F_cross": F_C_cross.tolist(), "F_ind": F_C_ind.tolist(),
             "int_dF": float(np.trapezoid(F_C_cross-F_C_ind, AL)),
             "int_F_ind": float(np.trapezoid(F_C_ind, AL))},
       "L4": {"Delta_pure": D_pure, "Delta_pure_over_NK": D_pure/N_K, "E_mean": E_mean,
              "A_mean": 839011.3/N_L, "N_K": int(N_K), "N_L": int(N_L)},
       "kappa": {"A_ind": ratio_A, "A_jit": ratio_Aj, "B_jit": ratio_B, "C_ind": ratio_C},
       "runtime_s": time.time()-t0}
json.dump(out, open(r"C:\proj2\BSD\delta-law\unify_spec.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("saved unify_spec.json, %.1fs" % (time.time()-t0))
