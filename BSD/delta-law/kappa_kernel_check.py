# -*- coding: utf-8 -*-
"""κ 核形构成：分箱 Δw(Δγ) 分别按 L4 核(λ归一)与 route2m 核(未归一)加权
验证：Δ_pred_L4 与 ∫dF_pred 同源（同一 Δw 分布），κ=核形×归一化
"""
import numpy as np, json, os, time

BASE = r"C:\Users\shtcl\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.sessions\38447505362182914\agents\m_0cwRdl91bFs\tmp_word_scatter"
t0 = time.time()
d = np.load(os.path.join(BASE, "zeros_T6e5.npz"))
Z = np.sort(d["zeta"].astype(np.float64)); L = np.sort(d["L"].astype(np.float64))
T = 6e5; lam = np.log(T); N_Z, N_L = len(Z), len(L); N_K = N_Z + N_L

BMAX = 10.0; NB = 100
edges = np.linspace(0, BMAX, NB+1); centers = 0.5*(edges[:-1]+edges[1:])
w1 = 4.0/(4.0+centers**2)                    # route2m 核（未归一）
wL = 4.0/(4.0+(lam*centers)**2)              # L4 核（λ 归一）
sinc = np.where(centers > 1e-9, np.sin(2*lam*centers)/(lam*centers), 2.0)  # ∫cos 权重

def binw(ref, other, edges, w1, wL):
    """对 ref×other（|Δγ|<BMAX）分箱累计 w1 与 wL"""
    b1 = np.zeros(NB); bL = np.zeros(NB)
    BLK = 200000
    for i0 in range(0, len(ref), BLK):
        i1 = min(i0+BLK, len(ref))
        g = ref[i0:i1]
        lo = np.searchsorted(other, g - BMAX); hi = np.searchsorted(other, g + BMAX)
        for k in range(len(g)):
            seg = other[lo[k]:hi[k]]
            if seg.size:
                dg = np.abs(seg - g[k])
                ids = np.searchsorted(edges, dg, side='right') - 1
                ok = (ids >= 0) & (ids < NB)
                if ok.any():
                    np.add.at(b1, ids[ok], w1_dg(dg[ok]))
                    np.add.at(bL, ids[ok], wL_dg(dg[ok]))
    return b1, bL

def w1_dg(x): return 4.0/(4.0+x*x)
def wL_dg(x): return 4.0/(4.0+(lam*x)**2)

# 真实
b1_r, bL_r = binw(Z, L, edges, w1, wL)
# jitter ×3
rng = np.random.default_rng(20261018)
b1_j = np.zeros(NB); bL_j = np.zeros(NB)
for it in range(3):
    Lj = np.sort(L + rng.uniform(-30, 30, size=len(L)))
    a, b = binw(Z, Lj, edges, w1, wL)
    b1_j += a; bL_j += b
b1_j /= 3; bL_j /= 3

dw1 = b1_r - b1_j; dwL = bL_r - bL_j

# 预测（L4 口径：Δ=Σ wL 差；route2m 口径：Σw1 差与 ∫dF）
Delta_pred_L4 = float(dwL.sum())                       # ≈ Δ_real − Δ_jit（L4 核）
Sumw1_diff = float(dw1.sum())                          # ≈ route2m 零频 Σw 差
intdF_pred = float(np.sum(dw1 * sinc)) * (2*np.pi/(T*lam))   # ∫dF 预测（α∈[0,2] sinc 权重）

r2m = json.load(open(os.path.join(BASE, "route2m.json"), encoding="utf-8"))
AL = np.array(r2m["AL"]); Fj = np.array(r2m["F_jit"]); dF = np.array(r2m["F_cross"])-Fj
intFj = float(np.trapezoid(Fj, AL)); intdF_meas = float(np.trapezoid(dF, AL))

print("===== 分箱核形验证（T=6e5）=====")
print(f"Δ_pred_L4（λ核 Σw差）        = {Delta_pred_L4:+.0f}   （实测 Δ=−72956）")
print(f"Σw1_diff（route2m 零频差）   = {Sumw1_diff:+.0f}   （实测 Δw≈−18299@c=1）")
print(f"∫dF_pred（sinc 加权）        = {intdF_pred:+.5f}   （实测 ∫dF=−0.0094）")
print(f"∫F_jit（route2m）            = {intFj:.4f}")
kappa_pred = (Delta_pred_L4/N_K) / (intdF_pred/intFj)
print(f"\nκ_pred = (Δ_pred/N_K)/(∫dF_pred/∫F_jit) = {kappa_pred:.3f}   （实测 κ=1.292）")
print(f"比值：Δ_pred_L4/Δ实测 = {Delta_pred_L4/-72956.4:.3f}")
print(f"比值：∫dF_pred/∫dF实测 = {intdF_pred/intdF_meas:.3f}")
print(f"\n分箱 Δw1 分布（累计，前 12 bin）:")
for i in range(12):
    print(f"  Δγ∈[{edges[i]:.1f},{edges[i+1]:.1f}]: Δw1={dw1[i]:+10.1f}  ΔwL={dwL[i]:+10.1f}")
print("耗时 %.1fs" % (time.time()-t0))
