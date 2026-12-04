# -*- coding: utf-8 -*-
"""Δ 常数定律 步骤2：配对谱常数层 vs 单边加权常数 的桥验证
对照 route2m.json（T=6e5 跨族 Montgomery 谱/jitter 基线）与 l4_multit.json（Δ 多 T）
"""
import numpy as np, json, os

BASE = r"C:\Users\shtcl\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.sessions\38447505362182914\agents\m_0cwRdl91bFs\tmp_word_scatter"
WORK = r"C:\Users\shtcl\Doubao\chats\2026-10-16\new-chat\d1_l4_work"

r2m = json.load(open(os.path.join(BASE, "route2m.json"), encoding="utf-8"))
AL = np.array(r2m["AL"]); Fc = np.array(r2m["F_cross"]); Fj = np.array(r2m["F_jit"])
dF = Fc - Fj

def trap(y, x):
    return float(np.trapezoid(y, x))

int_Fc, int_Fj, int_dF = trap(Fc, AL), trap(Fj, AL), trap(dF, AL)
print("===== 配对谱一阶积分（T=6e5, α∈[0,2]）=====")
print(f"∫F_cross = {int_Fc:.4f}   ∫F_jit = {int_Fj:.4f}   ∫dF = {int_dF:+.4f}")
print(f"∫F_cross/∫F_jit = {int_Fc/int_Fj:.4f}    ∫dF/∫F_jit = {int_dF/int_Fj*100:+.2f}%")

mult = json.load(open(os.path.join(WORK, "l4_multit.json"), encoding="utf-8"))
print("\n===== 单边加权 Δ（多 T）=====")
print("T        Δ/N_K      Δ/√N_L    mean_A   var_A   N_K")
rows = []
for r in mult["results"]:
    print(f"{r['T']:>8.0f}  {r['Delta_over_NK']*100:+.4f}%  {r['Delta_over_sqrtNl']:+.2f}  {r['mean_A']:.4f}  {r['var_A']:.4f}  {r['N_K']:.0f}")
    rows.append(r)

# T=6e5 对照（route2m 同 T）
r6 = [r for r in rows if abs(r["T"]-6e5) < 1][0]
ratio_spectral = int_dF/int_Fj          # 配对谱相对负偏
ratio_delta = r6["Delta_over_NK"]       # 单边加权相对负偏
print("\n===== 桥系数 =====")
print(f"配对谱相对负偏 ∫dF/∫F_jit = {ratio_spectral*100:+.3f}%")
print(f"单边加权相对负偏 Δ/N_K     = {ratio_delta*100:+.3f}%")
print(f"换算系数 κ = Δ/N_K ÷ (∫dF/∫F_jit) = {ratio_delta/ratio_spectral:.3f}")
print(f"反验：κ × (∫dF/∫F_jit) = {ratio_delta*100:+.3f}%")

# Δ 的显著性口径（诚实披露）
N_L = r6["N_l"]
print("\n===== Δ 显著性口径 =====")
print(f"Δ/√N_L            = {r6['Delta_over_sqrtNl']:+.1f}（单位标准差/点）")
print(f"Δ/√(N_L·var_A)    = {r6['Delta']/np.sqrt(N_L*r6['var_A']):+.1f}（含实测方差）")
print(f"Δ/N_K             = {r6['Delta_over_NK']*100:+.3f}%")

out = {"int_F_cross": int_Fc, "int_F_jit": int_Fj, "int_dF": int_dF,
       "ratio_spectral": ratio_spectral, "ratio_delta": ratio_delta,
       "kappa": ratio_delta/ratio_spectral}
json.dump(out, open(r"C:\proj2\BSD\delta-law\bridge_step2.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\nsaved bridge_step2.json")
