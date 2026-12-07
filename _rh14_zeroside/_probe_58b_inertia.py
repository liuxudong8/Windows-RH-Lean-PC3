# -*- coding: utf-8 -*-
"""58b: U 的交叉二次型的矩阵版（Toeplitz + 秩一），看负惯性指数与余量。

B_ij = pole_ij - prime_ij - arch_ij
      f_i(u) = exp(-(u-u_i)^2/(2 s^2))
      h_ij(u) = f_i * ftilde_j (u) = s*sqrt(pi)*exp(-(u-d)^2/(4 s^2)), d = u_i-u_j
pole_ij = 2*pi*s^2*exp(s^2/4)   (相位 exp(i d/2) 是 U(1) 规范，酉相似不改变特征值，丢掉)
"""
import math
import numpy as np

SIGMA = 0.5


def sieve_lambda(nmax):
    lam = [0.0] * (nmax + 1)
    spf = list(range(nmax + 1))
    i = 2
    while i * i <= nmax:
        if spf[i] == i:
            for j in range(i * i, nmax + 1, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1
    for n in range(2, nmax + 1):
        p = spf[n]
        m = n // p
        if m % p == 0:
            lam[n] = lam[m]
        elif m == 1:
            lam[n] = math.log(p)
        else:
            lam[n] = 0.0
    return lam


def prime_of_d(d, sg, lam):
    nmax = len(lam) - 1
    lo = int(math.exp(max(d - 8 * sg, 1e-3)))
    hi = min(int(math.exp(d + 8 * sg)) + 2, nmax)
    acc = 0.0
    for n in range(max(lo, 2), hi + 1):
        if lam[n]:
            u = math.log(n)
            acc += lam[n] / math.sqrt(n) * math.exp(-(u - d) ** 2 / (4 * sg * sg))
    return sg * math.sqrt(math.pi) * acc


def arch_of_d(d, sg):
    L = 12 * sg
    u = np.linspace(d - L, d + L, 200001)
    u = np.where(np.abs(u) < 1e-9, 1e-9, u)
    kk = np.exp(-u / 2.0) / np.expm1(2.0 * u) - 1.0 / (2.0 * u)
    return sg * math.sqrt(math.pi) * float(np.trapezoid(np.exp(-(u - d) ** 2 / (4 * sg * sg)) * kk, u))


def build(N, dsep, u0, sg):
    dmax = (N - 1) * dsep
    nmax = int(math.exp(u0 + dmax + 12 * sg)) + 2
    lam = sieve_lambda(nmax)
    ds = sorted({round(abs(k * dsep), 10) for k in range(N)})
    pv = {d: prime_of_d(d, sg, lam) for d in ds}
    av = {d: arch_of_d(d, sg) for d in ds}
    pole = 2 * math.pi * sg * sg * math.exp(sg * sg / 4.0)
    B = np.zeros((N, N))
    for i in range(N):
        for j in range(N):
            d = round(abs(i - j) * dsep, 10)
            B[i, j] = pole - pv[d] - av[d]
    return B, pole, nmax


print(' sg   N   dsep    nmax      min_eig      max_eig     margin    neg')
rows = []
for sg in (0.5, 0.35):
    for dsep in (0.30, 0.20):
        for N in (6, 8, 10, 12):
            B, pole, nmax = build(N, dsep, 4.0, sg)
            ev = np.linalg.eigvalsh(B)
            margin = ev[0] / ev[-1]
            neg = int((ev < 0).sum())
            rows.append(dict(sigma=sg, N=N, dsep=dsep, nmax=nmax,
                             min=float(ev[0]), max=float(ev[-1]),
                             margin=float(margin), neg=neg,
                             ev=list(map(float, ev))))
            print('%.2f  %2d  %.2f  %8d  %11.4e  %11.4e  %9.3e  %3d'
                  % (sg, N, dsep, nmax, ev[0], ev[-1], margin, neg))

print('\n--- smallest eigenvalues, detailed (sg=0.5, dsep=0.30) ---')
for r in rows:
    if r['sigma'] == 0.5 and r['dsep'] == 0.30:
        print('N=%2d  ' % r['N'] + '  '.join('%.2e' % x for x in r['ev'][:4]))

import json
json.dump(rows, open(r'C:\proj2\_rh14_zeroside\_probe_58b_inertia.json', 'w', encoding='utf-8'), indent=1)
print('\nsaved')