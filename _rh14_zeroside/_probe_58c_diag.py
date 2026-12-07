# -*- coding: utf-8 -*-
"""58c: 诊断 58b 的负特征值从哪来 —— 低频(全1)模态 vs pole 秩一项的竞争。"""
import math
import numpy as np
from _probe_58b_inertia import build, sieve_lambda, prime_of_d, arch_of_d

sg, dsep, u0, N = 0.5, 0.30, 4.0, 12
B, pole, nmax = build(N, dsep, u0, sg)
ev, V = np.linalg.eigh(B)
v = V[:, 0]

print('pole (exp(+s^2/4)) =', pole)
print('eigs min/max =', ev[0], ev[-1])
print('min eigvec (normalized):')
print(np.round(v / v[0], 4))
one = np.ones(N)
print('cos(v_min, 1) =', abs(float(v @ one) / (np.linalg.norm(v) * np.sqrt(N))))
print('cos(v_min, alt) =', abs(float(v @ ((-1) ** np.arange(N))) / (np.linalg.norm(v) * np.sqrt(N))))

print('\n--- 三项分解 ---')
lam = sieve_lambda(nmax)
ds = sorted({round(abs(k * dsep), 10) for k in range(N)})
pv = {d: prime_of_d(d, sg, lam) for d in ds}
av = {d: arch_of_d(d, sg) for d in ds}
P = np.zeros((N, N)); Pr = np.zeros((N, N)); Ar = np.zeros((N, N))
for i in range(N):
    for j in range(N):
        d = round(abs(i - j) * dsep, 10)
        P[i, j] = pole; Pr[i, j] = pv[d]; Ar[i, j] = av[d]
print('eig(pole 秩一) =', np.round(np.linalg.eigvalsh(P), 3))
print('eig(-prime)   =', np.round(np.linalg.eigvalsh(-Pr), 3))
print('eig(-arch)    =', np.round(np.linalg.eigvalsh(-Ar), 3))
print('eig(-prime-arch) =', np.round(np.linalg.eigvalsh(-Pr - Ar), 3))

print('\n--- 全1方向 ---')
print('1^T B 1 =', float(one @ B @ one), ' pole part =', N * N * pole,
      ' prime part =', -float(one @ Pr @ one), ' arch part =', -float(one @ Ar @ one))

print('\n--- 两种 pole 定标对比 ---')
for tag, fac in (('exp(+s^2/4)', math.exp(sg * sg / 4.0)), ('exp(-s^2/4)', math.exp(-sg * sg / 4.0))):
    B2 = B - (pole - 2 * math.pi * sg * sg * fac) * np.ones((N, N))
    e2 = np.linalg.eigvalsh(B2)
    print('%s  pole=%.4f  min=%+.4f  max=%.4f  margin=%+.3e'
          % (tag, 2 * math.pi * sg * sg * fac, e2[0], e2[-1], e2[0] / e2[-1]))

print('\n--- 把 pole 项放大 k 倍 ---')
for k in (1, 2, 5, 10):
    B3 = B + (k - 1) * pole * np.ones((N, N))
    e3 = np.linalg.eigvalsh(B3)
    print('k=%4.1f  min=%+.4f  neg=%d' % (k, e3[0], int((e3 < 0).sum())))