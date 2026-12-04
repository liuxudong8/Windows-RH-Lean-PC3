# -*- coding: utf-8 -*-
"""θ₀_Lev（ζ_K 纯同族 Levinson 极限）量级估计——先看动静
不动大计算，用既有 BCHB 12 组 + 谱层 c_main 做诚实量级估计：
1. BCHB 比值 c_tot=c_zz+c_ll+c_cross（短 mollifier）随 θ 的饱和行为
2. 谱层 c_main=∫(F_zz+F_ll)K（route2m，O(1) 量级）
3. Conrey 标定：ζ 的 κ=0.4 ⟹ c_ζ≈2.18；ζ_K 的 c_main 相对比例
4. θ₀_Lev=1−(1/R)log c_main 的区间
"""
import numpy as np, json

R = 1.3
# 1) BCHB 12 组
b = json.load(open(r"C:\proj2\BSD\bchb_calib\bchb_calib.json", encoding="utf-8"))
print("== BCHB 比值 c_tot（短 mollifier，随 θ/T）==")
for k, v in b.items():
    print("  %s: c_zz=%7.2f c_ll=%7.2f c_cross=%+7.2f c_tot=%7.1f σ₀=%.3f η/c_tot=%.1f%%"
          % (k, v["c_zz"], v["c_ll"], v["c_cross"], v["c_tot"], v["sigma0"], -v["c_cross"]/v["c_tot"]*100))

# 2) 谱层 c_main（route2m 输出）
print("\n== 谱层 c_main=∫(F_zz+F_ll)K（O(1) 量级）==")
for th, cm in [(0.2,1.07),(0.3,1.88),(0.4,2.45),(0.45,2.79),(0.5,3.20),(0.55,4.02)]:
    thK = 1.0 - (1.0/R)*np.log(cm)
    print("  θ=%.2f  c_main_spec=%.2f  θ₀_Lev=1−(1/R)log c_main=%.3f" % (th, cm, thK))

# 3) Conrey 标定对照：ζ 的 κ=0.4 ⟹ c_ζ≈2.18
c_zeta = np.exp(R*(1-0.4))
print("\n== Conrey 标定 ==")
print("  ζ 的 c（κ=0.4 反推）= %.2f" % c_zeta)
print("  ζ_K 谱层 c_main/c_ζ: θ=0.4→%.1f倍, θ=0.5→%.1f倍" % (2.45/c_zeta, 3.20/c_zeta))

# 4) 归一化外推：BCHB 短 mollifier c_tot 的 t^{1−2σ₀} 增长校正
print("\n== BCHB c_tot 增长校正（t^{1−2σ₀}, t̄=1.5T 中点）==")
for k, v in b.items():
    if v["theta"] != 0.4: continue
    T = v["T"]; L = v["L"]
    g = 1.0-2.0*v["sigma0"]  # = 2R/L
    tbar = 1.5*T
    c_norm = v["c_tot"]*(tbar**-g)
    thK = 1.0 - (1.0/R)*np.log(max(c_norm,1e-9))
    print("  %s: c_tot=%.1f  t^{%.3f} 校正后 c_norm=%.2f  θ₀_Lev=%.3f" % (k, v["c_tot"], g, c_norm, thK))

print("\n== 结论区间 ==")
print("  谱层 c_main∈[1.9,4.0] ⟹ θ₀_Lev∈[%.3f, %.3f]" % (1-(1/R)*np.log(4.0), 1-(1/R)*np.log(1.9)))
print("  BCHB 校正 c_norm∈[7,10] ⟹ θ₀_Lev∈[%.3f, %.3f]" % (1-(1/R)*np.log(10.0), 1-(1/R)*np.log(7.0)))
print("  对照：Lamzouri 并集界 0.6725；ζ 的 Levinson κ=0.40")
