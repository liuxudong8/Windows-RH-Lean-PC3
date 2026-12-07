# -*- coding: utf-8 -*-
"""53: 换空间的第一层——把 nu 换成 Hankel 的惯性指数（整数）。
H_{ij} = p_{i+j+1} (i,j>=0)，对应测度 y*mu（有限正测度），因为 p_0 = sum 1 发散。
RH  <=>  H 半正定 <=> 惯性指数 (pi,nu,delta) 的 nu = 0。
再加扰动测试：p_1 加 +-1e-6 / 1e-8，看 nu 是否稳定。
"""
import json
import mpmath as mp

mp.mp.dps = 100
OUT = r'C:\proj2\_rh14_zeroside'
d = json.load(open(OUT + r'\_probe_52.json', encoding='utf-8'))
p = [mp.mpf(x) for x in d['p']]      # p[0] = p_1, p[k] = p_{k+1}


def ldl_inertia(A, n):
    """返回 (负主元数, 最小|D_k|/|A_kk|)。"""
    L = mp.matrix(n, n)
    D = []
    for j in range(n):
        s = A[j, j]
        for k in range(j):
            s -= L[j, k] ** 2 * D[k]
        if s == 0:
            return None, mp.mpf(0)
        D.append(s)
        L[j, j] = mp.mpf(1)
        for i in range(j + 1, n):
            t = A[i, j]
            for k in range(j):
                t -= L[i, k] * L[j, k] * D[k]
            L[i, j] = t / s
    neg = sum(1 for x in D if x < 0)
    ratios = [abs(D[j]) / abs(A[j, j]) for j in range(n)]
    return neg, min(ratios), D


def build(pv, n):
    A = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            A[i, j] = pv[i + j]
    return A


print('=== inertia of H_N (H_ij = p_{i+j+1}) ===')
print('  N   neg   min|D_k/A_kk|   D_k signs')
res = []
for n in range(2, 7):
    A = build(p, n)
    neg, mr, D = ldl_inertia(A, n)
    res.append(dict(N=n, neg=neg, minratio=float(mr)))
    print('  %d   %3d   %.3e        %s' % (n, neg, float(mr), ''.join('+' if x > 0 else '-' for x in D)))

print('\n=== perturbation: p_1 -> p_1 + eps ===')
for eps in ['1e-6', '1e-8', '1e-10', '-1e-6', '-1e-8']:
    pv = list(p)
    pv[0] = p[0] + mp.mpf(eps)
    neg, mr, D = ldl_inertia(build(pv, 6), 6)
    print('  eps=%-8s  neg=%d   signs=%s' % (eps, neg, ''.join('+' if x > 0 else '-' for x in D)))

print('\n=== eigen (mpmath, N=6) ===')
A6 = build(p, 6)
try:
    E = mp.eigsy(A6)
    Es = sorted(float(x) for x in E)
    print('  min eig = %.3e   max eig = %.3e   cond = %.1e' % (Es[0], Es[-1], Es[-1] / Es[0] if Es[0] != 0 else float('inf')))
except Exception as e:
    print('  eigsy failed:', e)

json.dump(res, open(OUT + r'\_probe_53.json', 'w', encoding='utf-8'), indent=1)
print('\nsaved _probe_53.json')