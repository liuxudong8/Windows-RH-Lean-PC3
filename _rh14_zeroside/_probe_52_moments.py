# -*- coding: utf-8 -*-
"""52: 文章用数值。
(A) Xi 的 Taylor 系数 -> 幂和 p_j = sum gamma^{-2j}；与 500 个零点直算对比。
(B) 用 p_0..p_{2M-1} 构造 Hankel -> Cholesky -> Jacobi -> Gaussian quadrature 节点，
    显示"前 M 个矩给的是 M 点 quadrature，不是零点集"。
"""
import json
import mpmath as mp

mp.mp.dps = 70
OUT = r'C:\proj2\_rh14_zeroside'
N = 448
ORDER = 40
RZ = mp.mpf('0.35')


def cauchy(f, radius, order, N):
    th = [2 * mp.pi * k / N for k in range(N)]
    ws = [radius * mp.expj(t) for t in th]
    vals = [f(w) for w in ws]
    out = []
    for n in range(order):
        s = mp.mpf(0)
        for k in range(N):
            s += vals[k] * mp.expj(-n * th[k])
        out.append(s / N / radius ** n)
    return out


print('cauchy ...')
zc = cauchy(lambda s: mp.zeta(mp.mpf('0.5') + s), RZ, ORDER, N)
gr = cauchy(lambda w: mp.gamma(mp.mpf('0.25') + w), mp.mpf('0.2'), ORDER, N)
gc = [gr[n] / mp.mpf(2) ** n for n in range(ORDER)]
A = [-mp.mpf(1) / 8, mp.mpf(0), mp.mpf(1) / 2]
lb = -mp.log(mp.pi) / 2
B = [lb ** n / mp.factorial(n) for n in range(ORDER)]


def conv(a, b):
    o = [mp.mpf(0)] * ORDER
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j in range(min(len(b), ORDER - i)):
            o[i + j] += ai * b[j]
    return o


g = conv(conv(conv(A, B), gc), zc)
pref = mp.pi ** (-mp.mpf(1) / 4)
g = [x * pref for x in g]
b = [mp.re((mp.mpc(0, 1) ** n) * g[n]) for n in range(ORDER)]
b0 = b[0]
c = [b[2 * m] / b0 for m in range(ORDER // 2)]   # Xi(t)/Xi(0) = 1 + sum c_m t^{2m}
print('Xi(0) =', mp.nstr(b0, 18))

# log(1+u) 展开到 20 阶 -> log Xi 的 t^{2j} 系数 -> p_j = -j*coeff
K = 12
u = [mp.mpf(0)] + [c[m] for m in range(1, K + 1)]     # u = sum_{m>=1} c_m t^{2m}
acc = [mp.mpf(0)] * (K + 1)
upow = [mp.mpf(0)] * (K + 1)
upow[0] = mp.mpf(1)
for k in range(1, K + 1):
    # upow = u^k  (截断)
    new = [mp.mpf(0)] * (K + 1)
    for i in range(K + 1):
        if upow[i] == 0:
            continue
        for j in range(1, K + 1 - i):
            new[i + j] += upow[i] * u[j]
    upow = new
    sgn = mp.mpf(1) if k % 2 == 1 else mp.mpf(-1)
    for i in range(K + 1):
        acc[i] += sgn * upow[i] / k
logcoef = acc   # log(Xi/Xi(0)) = sum_j logcoef[j] t^{2j}
p = [mp.mpf(0)] + [-mp.mpf(j) * logcoef[j] for j in range(1, K + 1)]

print('\n(A) p_j from Taylor vs from 500 zeros')
gams = [float(x) for x in json.load(open(OUT + r'\_probe_47_gammas.json', encoding='utf-8'))]
y = [1.0 / (x * x) for x in gams]
print('  j   p_j(Taylor)              p_j(zeros)               rel diff')
rows = []
for j in range(1, 9):
    pz = sum(v ** j for v in y)
    rel = abs(mp.mpf(pz) - p[j]) / abs(p[j])
    rows.append(dict(j=j, p_taylor=float(p[j]), p_zeros=pz, rel=float(rel)))
    print('  %2d  %-22s %-22s %.2e' % (j, mp.nstr(p[j], 14), '%.10e' % pz, float(rel)))

# (B) Hankel -> Cholesky -> Jacobi -> nodes, M = 5 needs p_0..p_9
Mq = 5
H = mp.matrix(Mq + 1, Mq + 1)
for i in range(Mq + 1):
    for j in range(Mq + 1):
        H[i, j] = p[i + j] if (i + j) <= K else mp.mpf(0)
try:
    Lc = mp.cholesky(H)
except Exception as e:
    print('cholesky failed:', e)
    Lc = None

nodes = []
weights = []
if Lc is not None:
    d = [Lc[i, i] for i in range(Mq + 1)]
    J = mp.matrix(Mq + 1, Mq + 1)
    for i in range(Mq + 1):
        J[i, i] = (d[i + 1] / d[i] if i < Mq else mp.mpf(0)) + (d[i] / d[i - 1] if i > 0 else mp.mpf(0))
    for i in range(Mq):
        J[i, i + 1] = J[i + 1, i] = d[i + 1] / d[i]
    try:
        E, V = mp.eigsy(J)
        idx = sorted(range(Mq + 1), key=lambda k: E[k])
        nodes = [E[k] for k in idx]
        for k in idx:
            weights.append(d[0] ** 2 * (V[0, k] ** 2))
    except Exception as e:
        print('eigsy failed:', e)

print('\n(B) Gaussian quadrature nodes (M=5) vs y_k = 1/gamma_k^2')
print('   node x_i            w_i               nearest 1/gamma_k^2   (k)')
for i, x in enumerate(nodes):
    best = min(range(len(y)), key=lambda k: abs(y[k] - float(x)))
    print('  %.6e      %.6e        %.6e   (%d)' % (float(x), float(weights[i]), y[best], best + 1))

print('\n  first 8 y_k for reference:')
for k in range(8):
    print('   k=%d  y=%0.6e  gamma=%0.5f' % (k + 1, y[k], gams[k]))

json.dump(dict(p=[float(x) for x in p[1:K + 1]],
               p_rows=rows,
               nodes=[float(x) for x in nodes],
               weights=[float(x) for x in weights],
               y=[float(x) for x in y[:12]],
               b0=float(b0)),
          open(OUT + r'\_probe_52.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('\nsaved _probe_52.json')