# -*- coding: utf-8 -*-
"""57c: closed loop.  contour -> moments -> Hankel Cholesky -> Jacobi -> nodes."""
import json
import mpmath as mp
import numpy as np

mp.mp.dps = 120
R = mp.mpf(12)
M = 512
NJ = 24          # moments used
N = 12           # nodes

Y1 = mp.mpf('5.005244123618687e-3')


def Xi(t):
    s = mp.mpf('0.5') + mp.mpc(0, 1) * t
    return mp.mpf('0.5') * s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)


print('contour sampling M=%d R=%g ...' % (M, R), flush=True)
re, im = [], []
for k in range(M):
    th = 2 * mp.pi * k / M
    t = R * mp.exp(mp.mpc(0, 1) * th)
    lg = mp.log(Xi(t))
    re.append(mp.re(lg))
    im.append(mp.im(lg))
    if k % 64 == 0:
        print('  ', k, flush=True)

imu = [im[0]]
for k in range(1, M):
    d = im[k] - im[k - 1]
    while d > mp.pi:
        d -= 2 * mp.pi
    while d < -mp.pi:
        d += 2 * mp.pi
    imu.append(imu[-1] + d)
logv = [mp.mpc(a, b) for a, b in zip(re, imu)]

print('DFT over %d moments ...' % NJ, flush=True)
# precompute roots of unity
om = [mp.exp(mp.mpc(0, -2) * mp.pi * k / M) for k in range(M)]
p = []
for j in range(1, NJ + 1):
    n = 2 * j
    S = mp.mpc(0)
    for k in range(M):
        S += logv[k] * (om[k] ** n)
    p.append(mp.re(-j * (S / M) / R ** (2 * j)))
print('  p_1 =', mp.nstr(p[0], 18))
print('  p_2 =', mp.nstr(p[1], 18))
print('  p_%d =' % NJ, mp.nstr(p[-1], 18))

# ---- Hankel for weight u*dnu : m_j = p_{j+1}/p_1 ----
m0 = p[0]
# weight u*dnu, u = y/y1 :  m_j = p_{j+1}/(p_1 * y1^j)
m = [p[j] / (m0 * Y1 ** j) for j in range(2 * N)]
m = [mp.re(x) for x in m]
print('  m_0..3 :', [mp.nstr(x, 10) for x in m[:4]])

print('moment matrix %dx%d, solving for monic OPs ...' % (N, N), flush=True)


def Pcoef(n):
    """monic P_n:  sum_j c_j m_{j+k} = delta_{k,n},  k=0..n ; c_n = 1"""
    A = mp.matrix(n + 1, n + 1)
    rhs = mp.matrix(n + 1, 1)
    for k in range(n + 1):
        for j in range(n + 1):
            A[k, j] = m[j + k]
        rhs[k] = 1 if k == n else 0
    c = mp.lu_solve(A, rhs)
    return [c[j] for j in range(n + 1)]


P = [Pcoef(n) for n in range(N)]

norm2 = []
for n in range(N):
    c = P[n]
    s = mp.mpf(0)
    for i in range(n + 1):
        for j in range(n + 1):
            s += c[i] * c[j] * m[i + j]
    norm2.append(s)

a = []
for n in range(N):
    c = P[n]
    s = mp.mpf(0)
    for i in range(n + 1):
        for j in range(n + 1):
            s += c[i] * c[j] * m[i + j + 1]
    a.append(s / norm2[n])

b = [mp.mpf(0)]
for n in range(1, N):
    b.append(mp.sqrt(norm2[n] / norm2[n - 1]))

print('  a_0..4 :', [mp.nstr(x, 10) for x in a[:5]])
print('  b_1..4 :', [mp.nstr(x, 10) for x in b[1:5]])
print('  b_%d   :' % (N - 1), mp.nstr(b[-1], 10))

# ---- Jacobi -> nodes ----
Jm = np.zeros((N, N))
for i in range(N):
    Jm[i, i] = float(a[i])
for i in range(N - 1):
    Jm[i, i + 1] = Jm[i + 1, i] = float(b[i + 1])

w, _ = np.linalg.eigh(Jm)
u = np.sort(w)[::-1]                       # largest first: u_1 = 1
y = u * float(Y1)
gam = 1.0 / np.sqrt(y)

gtrue = np.array(json.load(open(r'C:\proj2\_rh14_zeroside\_probe_47_gammas.json'))[:N], dtype=float)

print('\n  k    gamma(contour)      gamma(true)        rel.err      y_k')
for k in range(N):
    rel = abs(gam[k] - gtrue[k]) / gtrue[k]
    print('  %2d  %.14e  %.14e  %.3e  %.6e' % (k + 1, gam[k], gtrue[k], rel, y[k]))