# -*- coding: utf-8 -*-
"""72：zeta 零点 Stieltjes 连分式系数（Jacobi 参数）实测，检查周期律"""
import json
import numpy as np

G = r'C:\proj2\_rh14_zeroside\_probe_47_gammas.json'
with open(G, 'r', encoding='utf-8') as f:
    gammas = [float(s) for s in json.load(f)]

print('zeros loaded:', len(gammas), 'gamma_min=%.6f gamma_max=%.6f' % (gammas[0], gammas[-1]))

# y_k = 1/gamma_k^2  (支撑在正实轴, RH <-> 全为正实数)
x = np.array([1.0 / (g * g) for g in gammas], dtype=np.float64)
x = np.sort(x)
N = len(x)
w = np.ones(N)

# Lanczos 三对角化 on diag(x), 初始向量 sqrt(w)
v = np.sqrt(w)
v = v / np.linalg.norm(v)
vprev = np.zeros(N)
bprev = 0.0

K = 60
a_list, b_list = [], []
V = []          # 存所有已生成的正交归一向量，用于全重正交化
for k in range(K):
    u = x * v
    a = float(np.dot(v, u))
    r = u - a * v
    if bprev != 0.0:
        r = r - bprev * vprev
    # 全重正交化两次
    for _ in range(2):
        for vj in V:
            r = r - np.dot(vj, r) * vj
    b = float(np.linalg.norm(r))
    a_list.append(a)
    if k > 0:
        b_list.append(bprev)
    if b < 1e-280:
        print('terminate at', k)
        break
    V.append(v)
    vprev = v
    v = r / b
    bprev = b

print('\na_k, b_k  (k = 1..%d)' % len(a_list))
print('%4s %14s %14s' % ('k', 'a_k', 'b_k'))
for i, a in enumerate(a_list):
    bb = b_list[i] if i < len(b_list) else float('nan')
    print('%4d %14.6e %14.6e' % (i + 1, a, bb))

b = np.array(b_list[2:], dtype=np.float64)   # 去掉前两个避免端点效应
kidx = np.arange(3, 3 + len(b), dtype=np.float64)

# 幂律拟合 b_k ~ C k^alpha
mask = b > 0
alpha, logC = np.polyfit(np.log(kidx[mask]), np.log(b[mask]), 1)
print('\npower law: b_k ~ %.6e * k^%.4f' % (np.exp(logC), alpha))

# 周期检测：对候选周期 p，看 b_{k+p}/b_k 的变异系数
print('\nperiodicity test: CV of ratio b_{k+p}/b_k')
for p in range(1, 9):
    if len(b) <= p + 3:
        break
    ratio = b[p:] / b[:-p]
    cv = float(np.std(ratio) / np.abs(np.mean(ratio)))
    print('  p=%d  mean=%.6f  cv=%.6f' % (p, float(np.mean(ratio)), cv))

# 与"光滑幂律"预测的偏差（若系数只有光滑主项，残差应单调下降）
pred = np.exp(logC) * kidx ** alpha
rel = np.abs(b - pred) / b
print('\nrelative deviation from fitted power law, last 10:')
for i in range(max(0, len(rel) - 10), len(rel)):
    print('  k=%3d  rel=%.4e' % (i + 3, rel[i]))

# 对照：若把 y 换成等比数列（真周期谱），b_k 应严格常数
print('\ncontrol: geometric spectrum y_k = r^k, r=0.9')
xc = np.array([0.9 ** k for k in range(N)], dtype=np.float64)
v = np.ones(N) / np.sqrt(N)
vprev = np.zeros(N)
bprev = 0.0
bs = []
for k in range(20):
    u = xc * v
    a = float(np.dot(v, u))
    r = u - a * v - bprev * vprev
    bb = float(np.linalg.norm(r))
    if k > 0:
        bs.append(bprev)
    vprev = v
    v = r / bb
    bprev = bb
print('  b_k (control, first 10): ' + ' '.join('%.4f' % t for t in bs[:10]))