# -*- coding: utf-8 -*-
"""49k: 截断 SVD 反演 Omega 的低分辨率形状。
F(a)=2πA(a)=∫_0^∞ e^{-a t} w(t) dt,  w(t)=Omega(sqrt t)/(2 sqrt t)
"""
import json
import math
import numpy as np

rows = json.load(open('_probe_49d.json', encoding='utf-8'))['data']
a_vals = np.array([r[0] for r in rows])
A_vals = np.array([r[1] for r in rows])
F = 2 * math.pi * A_vals

# t 均匀网格
Nt = 30
tmax = 30.0
dt = tmax / Nt
tmid = (np.arange(Nt) + 0.5) * dt
K = np.exp(-np.outer(a_vals, tmid)) * dt

U, s, Vt = np.linalg.svd(K, full_matrices=False)
print('奇异值：', ' '.join('%.2e' % x for x in s))
print('相对：  ', ' '.join('%.2e' % (x / s[0]) for x in s))

for keep in (4, 6, 8, 10):
    inv_s = np.where(np.arange(len(s)) < keep, 1.0 / s, 0.0)
    w = Vt.T @ (inv_s * (U.T @ F))
    pred = K @ w
    rel = np.linalg.norm(pred - F) / np.linalg.norm(F)
    print('\n--- keep=%d  relres=%.3e ---' % (keep, rel))
    print('   r      Omega(r)')
    for i in range(0, Nt, 2):
        t = tmid[i]
        r = math.sqrt(t)
        print('  %5.2f  %11.4f' % (r, 2 * r * w[i]))

# 与候选比较（keep=6）
keep = 6
inv_s = np.where(np.arange(len(s)) < keep, 1.0 / s, 0.0)
w = Vt.T @ (inv_s * (U.T @ F))
import mpmath as mp
mp.mp.dps = 20
print('\n=== keep=6 与 Re psi(1/4+ir/2)-log pi 比较 ===')
print('   r      Omega_SVD     Re psi - logpi    比值')
for i in range(0, Nt, 2):
    t = tmid[i]
    r = math.sqrt(t)
    om = 2 * r * w[i]
    ps = float(mp.re(mp.digamma(mp.mpf(1) / 4 + mp.mpf(0.5) * 1j * r)))
    cand = ps - math.log(math.pi)
    print('  %5.2f  %11.4f  %15.4f  %8.3f' % (r, om, cand, om / cand))