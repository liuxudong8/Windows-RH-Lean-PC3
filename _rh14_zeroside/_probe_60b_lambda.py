# -*- coding: utf-8 -*-
"""60b: de Bruijn-Newman 常数 t*。

链条：
  p_j = sum_k gamma_k^{-2j}   (52 号的 log 系数，即幂和)
  log Xi = log Xi(0) - sum_j (z^{2j}/j) p_j
  s_k = [z^{2k}] Xi/Xi(0)    由 exp 递推
  H_t(z) = sum_k C_k(t) z^{2k}
  C_k(t) = sum_j (-1)^j t^j/j! * (2k+2j)!/(2k)! * s_{k+j}
  L = log H_t (由 C 递推),  M_j = -j L_j  (= sum_k v_k^{-j}, v_k 为 H_t 零点的平方)
  H_t 零点全实 <=> Hankel(M) 正定
"""
import json
import os
import mpmath as mp

mp.mp.dps = 380
BASE = r'C:\proj2\_rh14_zeroside'
N = 20          # Hankel 阶
KMAX = 44       # 需要的 M 个数


def load_p():
    d = json.load(open(os.path.join(BASE, '_probe_57_p_n50.json'), encoding='utf-8'))
    if isinstance(d, dict):
        for key in ('p', 'pj', 'p_j', 'coeffs', 'moments'):
            if key in d:
                d = d[key]
                break
    return [mp.mpf(str(x)) for x in d]


p = load_p()            # p[0] = p_1
P = [mp.mpf(0)] + p     # P[j] = p_j, j>=1
JD = len(P) - 1
print('p_1 =', mp.nstr(P[1], 8), ' p_%d =' % JD, mp.nstr(P[JD], 6))


def build_s(nmax):
    """s_k = [z^{2k}] Xi/Xi(0),  s_0 = 1,  s_k = (1/k) sum_{j=1..k} (-p_j) s_{k-j}"""
    s = [mp.mpf(1)]
    for k in range(1, nmax + 1):
        acc = mp.mpf(0)
        for j in range(1, k + 1):
            acc += (-P[j]) * s[k - j]
        s.append(acc / k)
    return s


S = build_s(min(JD, 92))
print('s_1 =', mp.nstr(S[1], 8), ' s_2 =', mp.nstr(S[2], 8), ' s_3 =', mp.nstr(S[3], 8))


def build_C(t, nmax):
    """C_k(t) = sum_j (-1)^j t^j/j! (2k+2j)!/(2k)! s_{k+j}"""
    C = []
    for k in range(nmax + 1):
        acc = mp.mpf(0)
        for j in range(0, min(JD, len(S) - 1) - k + 1):
            acc += ((-1) ** j) * (t ** j) / mp.factorial(j) \
                   * mp.factorial(2 * k + 2 * j) / mp.factorial(2 * k) * S[k + j]
        C.append(acc)
    return C


def log_coeffs(C, nmax):
    """C = exp(L): L_k = C_k - (1/k) sum_{m<k} m L_m C_{k-m}"""
    L = [mp.log(C[0])]
    for k in range(1, nmax + 1):
        acc = mp.mpf(0)
        for m in range(1, k):
            acc += m * L[m] * C[k - m]
        L.append(C[k] - acc / k)
    return L


def hankel_min_pivot(M, n):
    """M[j] = -j L_j (j>=1), M[0]=1"""
    A = [[M[i + jj] for jj in range(n)] for i in range(n)]
    Lm = [[mp.mpf(0)] * n for _ in range(n)]
    piv = []
    for i in range(n):
        for j in range(i + 1):
            val = A[i][j]
            for k in range(j):
                val -= Lm[i][k] * Lm[j][k]
            if i == j:
                piv.append(val)
                if val <= 0:
                    return val, None
                Lm[i][i] = mp.sqrt(val)
            else:
                Lm[i][j] = val / Lm[j][j]
    return min(piv), max(piv)


print('\n t=0 check: M_j should equal p_j')
C0 = build_C(mp.mpf(0), KMAX)
L0 = log_coeffs(C0, KMAX)
M0 = [mp.mpf(1)] + [-j * L0[j] for j in range(1, KMAX + 1)]
for j in (1, 2, 3, 8, 15):
    print('  j=%2d  M_j=%s  p_j=%s  rel=%.2e'
          % (j, mp.nstr(M0[j], 8), mp.nstr(P[j], 8),
             float(abs(M0[j] - P[j]) / abs(P[j]))))

print('\n   t      min_pivot        max_pivot      |C0|')
rows = []
for tv in [-0.10, -0.05, 0.0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30]:
    t = mp.mpf(str(tv))
    C = build_C(t, KMAX)
    L = log_coeffs(C, KMAX)
    M = [mp.mpf(1)] + [-j * L[j] for j in range(1, KMAX + 1)]
    # 52 号口径：权重 u dν，矩 m_j = M_{j+1}/M_1（因为 M_j = sum u_k^{-j}）
    Mi = [M[j] for j in range(KMAX + 1)]
    Mn = [Mi[j + 1] / Mi[1] for j in range(2 * N - 1)]
    mn, mx = hankel_min_pivot(Mn, N)
    if mx is None:
        print('%6.3f  %16.6e   (negative pivot)' % (tv, mn))
        rows.append(dict(t=tv, min=float(mn), max=None))
        continue
    print('%6.3f  %16.6e  %16.6e  %12.4e' % (tv, mn, mx, abs(C[0])))
    rows.append(dict(t=tv, min=float(mn), max=float(mx), c0=float(abs(C[0]))))

json.dump(rows, open(os.path.join(BASE, '_probe_60_lambda.json'), 'w'), indent=1)
print('\nsaved _probe_60_lambda.json')