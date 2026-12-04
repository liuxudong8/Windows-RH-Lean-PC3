# -*- coding: utf-8 -*-
"""诊断：jitter 基线偏离期望？同 l4_multit 口径（W=R/λ, E=log(t/2π)/λ）
算 Δ_real（复现 −72956）与 Δ_jitter（L+U(±30)，3 次）同口径对照
"""
import numpy as np, json, time, sys

NPZ = r"C:\Users\shtcl\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.sessions\38447505362182914\agents\m_0cwRdl91bFs\tmp_word_scatter\zeros_T6e5.npz"

def wfun(u): return 4.0/(4.0+u*u)

def window_sum(roots, t, W, ell):
    lo = np.searchsorted(roots, t - W); hi = np.searchsorted(roots, t + W)
    if lo >= hi: return 0.0
    u = (roots[lo:hi] - t) * ell
    return float(np.sum(wfun(u)))

def run(z_full, l_pts, T, R=20.0):
    ell = np.log(T); W = R/ell
    z = z_full[z_full <= T]
    N_z = len(z)
    B = 2000
    S = 0.0
    for i in range(0, len(l_pts), B):
        tb = l_pts[i:i+B]
        S += float(sum(window_sum(z, tt, W, ell) for tt in tb))
    E = float(np.sum(np.log(l_pts/(2.0*np.pi))/ell))
    return S, E, len(l_pts)

d = np.load(NPZ)
z_full = np.sort(d["zeta"]); l_full = np.sort(d["L"])
T = 6e5
l_mask = l_full[(l_full >= 12.0) & (l_full <= T - 20.0/np.log(T))]

t0 = time.time()
S_r, E_r, n = run(z_full, l_mask, T)
print("真实: S=%.1f E=%.1f Delta=%.1f  Delta/N_K=%.6f (复现期望 −72956)"
      % (S_r, E_r, S_r-E_r, (S_r-E_r)/(len(z_full)+len(l_full))))
rng = np.random.default_rng(20261018)
for amp in [1.0, 3.0, 10.0, 30.0]:
    ds = []
    for it in range(2):
        Lj = np.sort(l_mask + rng.uniform(-amp, amp, size=len(l_mask)))
        S_j, E_j, _ = run(z_full, Lj, T)
        ds.append(S_j - E_j)
    print("jitter U(±%4.1f): Δ_jitter = %+.1f (2次: %+.1f, %+.1f)  Δ_real−Δ_jitter = %+.1f"
          % (amp, np.mean(ds), ds[0], ds[1], (S_r-E_r)-np.mean(ds)))
print("耗时 %.1fs" % (time.time()-t0))
