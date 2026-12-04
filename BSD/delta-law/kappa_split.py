# -*- coding: utf-8 -*-
"""κ 三因子分离：核宽度微分 + α 窗口截断 + jitter 幅度
目标：拆解 κ=1.292 的构成（归一化/核尺度/角/基线因子）
零频 F(0)∝Σw：无 α 循环，快。α 积分用 route2m.json 已有谱。
"""
import numpy as np, json, os, time

BASE = r"C:\Users\shtcl\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.sessions\38447505362182914\agents\m_0cwRdl91bFs\tmp_word_scatter"
t0 = time.time()
d = np.load(os.path.join(BASE, "zeros_T6e5.npz"))
Z = np.sort(d["zeta"].astype(np.float64)); L = np.sort(d["L"].astype(np.float64))
T = 6e5; lam = np.log(T); N_Z, N_L = len(Z), len(L)

def sumw(ref, other, c, win):
    """Σ 4/(4+(c·Δγ)²)，Δγ=ref−other，|Δγ|<win（searchsorted 加速）"""
    tot = 0.0
    BLK = 200000
    for i0 in range(0, len(ref), BLK):
        i1 = min(i0+BLK, len(ref))
        g = ref[i0:i1]
        lo = np.searchsorted(other, g - win); hi = np.searchsorted(other, g + win)
        for k in range(len(g)):
            seg = other[lo[k]:hi[k]]
            if seg.size:
                dg = seg - g[k]
                tot += np.sum(4.0/(4.0+(c*dg)**2))
    return tot

rng = np.random.default_rng(20261018)
Lj = np.sort(L + rng.uniform(-30, 30, size=len(L)))

print("===== 表1：核宽度 c 微分（jitter U(−30,30) 3 次平均；win=8.4）=====")
print(f"{'c':>6} {'Σw_real':>14} {'Σw_jit':>14} {'Δw=real−jit':>14} {'Δ(c) 单向':>14} {'比值 双向/单向':>14}")
cs = [1.0, 2.0, 4.0, 8.0, lam, 30.0]
for c in cs:
    win = min(8.4, 4.0/c + 0.5)
    w_real = sumw(Z, L, c, win)
    w_jit = 0.0
    for it in range(3):
        Lj = np.sort(L + rng.uniform(-30, 30, size=len(L)))
        w_jit += sumw(Z, Lj, c, win)
    w_jit /= 3
    # 单向（L4 口径）：Δ(c)=Σ_{γL}(A(γL)−1)，A=Σ_γ w(cΔγ)（对 γL 求和 ζ 的窗口）
    A_vals = np.zeros(len(L))
    BLK = 200000
    for i0 in range(0, len(L), BLK):
        i1 = min(i0+BLK, len(L)); g = L[i0:i1]
        lo = np.searchsorted(Z, g - win); hi = np.searchsorted(Z, g + win)
        for k in range(len(g)):
            seg = Z[lo[k]:hi[k]]
            if seg.size:
                dg = seg - g[k]
                A_vals[i0+k] = np.sum(4.0/(4.0+(c*dg)**2))
    Delta_c = float(np.sum(A_vals - 1.0))
    dw = w_real - w_jit
    print(f"{c:>6.2f} {w_real:>14.1f} {w_jit:>14.1f} {dw:>14.1f} {Delta_c:>14.1f} {Delta_c/dw if dw!=0 else float('nan'):>14.3f}")
print(f"参考：Δ(L4 口径 λ=logT)={-72956.4:.0f}；Σw差(route2m c=1)≈−18298；比值≈3.99")

print("\n===== 表2：α 窗口截断（route2m.json 已有谱）=====")
r2m = json.load(open(os.path.join(BASE, "route2m.json"), encoding="utf-8"))
AL = np.array(r2m["AL"]); Fc = np.array(r2m["F_cross"]); Fj = np.array(r2m["F_jit"]); dF = Fc-Fj
for hi in [1.0, 1.5, 2.0, 2.5, 3.0]:
    m = AL <= hi
    idF = np.trapezoid(dF[m], AL[m]); iFj = np.trapezoid(Fj[m], AL[m])
    print(f"α∈[0,{hi:.1f}]: ∫dF={idF:+.4f}  ∫F_jit={iFj:.4f}  ∫dF/∫F_jit={idF/iFj*100:+.3f}%  κ_eff={(-0.03394)/(idF/iFj):.3f}")

print("\n===== 表3：jitter 幅度（c=1 零频）=====")
for amp in [1.0, 3.0, 10.0, 30.0]:
    wj = 0.0
    for it in range(3):
        Lj = np.sort(L + rng.uniform(-amp, amp, size=len(L)))
        wj += sumw(Z, Lj, 1.0, 8.4)
    wj /= 3
    wr = sumw(Z, L, 1.0, 8.4)
    print(f"U(−{amp:>4.1f},{amp:>4.1f}): Σw_jit={wj:>12.1f}  Δw={wr-wj:>+12.1f}  Δw/Σw_jit={ (wr-wj)/wj*100:+.4f}%")
print("耗时 %.1fs" % (time.time()-t0))
