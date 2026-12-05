# -*- coding: utf-8 -*-
"""49p: 把 ĥ 压到 γ1 = 14.134725 上，扫 (m, a)，比较四点式与零点侧。

ĥ(t) = e^{-a(t-m)²} + e^{-a(t+m)²}   （偶、实、≥0）
h(u) = (1/π)√(π/a) e^{-u²/4a} cos(mu)
W    = Σ_ρ ĥ(γ_ρ) = 2 Σ_{γ_k>0} ĥ(γ_k)
四点式: pole − prime − omega
"""
import json
import math
import mpmath as mp

mp.mp.dps = 25
G1 = 14.13472514173469379

# ---- 零点缓存 ----
gams = [float(x) for x in json.load(open(r'C:\proj2\_rh14_zeroside\_probe_47_gammas.json', encoding='utf-8'))]
print('zeros loaded:', len(gams), 'gamma_max = %.6f' % gams[-1])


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
        mm = n // p
        if mm % p == 0:
            lam[n] = lam[mm]
        elif mm == 1:
            lam[n] = math.log(p)
        else:
            lam[n] = 0.0
    return lam


_logpi = math.log(math.pi)


def Omega(t):
    t = mp.mpf(t)
    return _logpi - mp.re(mp.digamma(mp.mpf(1) / 4 + mp.mpf(0.5) * 1j * t))


def omega_int(a, m):
    """(1/2π)∫ ĥ Ω dt，直接对 t 积分（不做缩放换元，否则 Ω 在 t = i/2 的
    奇点会被拖到 s ≈ -√a·m，紧贴积分线，tanh-sinh 不收敛）。"""
    half = m + 10.0 / mp.sqrt(a)

    def f(t):
        t = mp.mpf(t)
        d1 = t - m
        d2 = t + m
        return (mp.e ** (-a * d1 * d1) + mp.e ** (-a * d2 * d2)) * Omega(t)

    tot = mp.quad(f, [-half, 0, half])
    return float(tot / (2 * mp.pi))


def hval(u, a, m):
    return (1.0 / math.pi) * math.sqrt(math.pi / a) * math.exp(-u * u / (4 * a)) * math.cos(m * u)


def row(a, m):
    sq = mp.sqrt(a)
    # 零点侧
    Wz = 0.0
    for g in gams:
        d1 = g - m
        d2 = g + m
        Wz += 2.0 * (math.exp(-a * d1 * d1) + math.exp(-a * d2 * d2))
    # pole: ĥ(i/2)+ĥ(-i/2) = 2 Re ĥ(i/2)
    z1 = mp.mpc(0, mp.mpf('0.5')) - m
    z2 = mp.mpc(0, mp.mpf('0.5')) + m
    pole = float(2 * mp.re(mp.e ** (-a * z1 * z1) + mp.e ** (-a * z2 * z2)))
    # prime
    nmax = max(3, int(math.exp(min(9 * math.sqrt(a) + 1.0, 40))) + 2)
    lam = sieve_lambda(nmax)
    pr = 0.0
    for n in range(2, nmax + 1):
        if lam[n]:
            u = math.log(n)
            pr += lam[n] / math.sqrt(n) * 2.0 * hval(u, a, m)
    om = omega_int(a, m)
    Wf = pole - pr - om
    rel = abs(Wf - Wz) / max(abs(Wz), 1e-300)
    depth = abs(Wf) / (abs(pole) + abs(pr) + abs(om) + 1e-300)
    return dict(a=a, m=m, pole=pole, prime=pr, omega=om, W_four=Wf, W_zero=Wz,
                rel=rel, depth=depth, nmax=nmax)


rows = []
print('\n=== A. 固定 m = γ1，扫宽度 a（ĥ 压在 γ1 上） ===')
print('     a        m         pole        prime      omega      W(4项)     W(零点)     rel      depth')
for a in (0.5, 0.2, 0.1, 0.05, 0.02, 0.01, 0.005, 0.002, 0.001, 5e-4, 2e-4, 1e-4):
    r = row(a, G1)
    rows.append(r)
    print('  %8.1e  %8.4f  %10.6f  %10.6f  %10.4f  %10.6f  %10.6f  %8.1e  %8.1e'
          % (r['a'], r['m'], r['pole'], r['prime'], r['omega'],
             r['W_four'], r['W_zero'], r['rel'], r['depth']))

print('\n=== B. 固定 a = 0.01，扫中心 m（0 → γ1 → 更高零点） ===')
print('     a        m         pole        prime      omega      W(4项)     W(零点)     rel      depth')
for m in (0.0, 3.0, 7.0, 10.0, G1, 18.0, 21.0220396, 25.0108576, 30.4248761):
    r = row(0.01, m)
    rows.append(r)
    print('  %8.1e  %8.4f  %10.6f  %10.6f  %10.4f  %10.6f  %10.6f  %8.1e  %8.1e'
          % (r['a'], r['m'], r['pole'], r['prime'], r['omega'],
             r['W_four'], r['W_zero'], r['rel'], r['depth']))

json.dump(rows, open(r'C:\proj2\_rh14_zeroside\_probe_49p.json', 'w', encoding='utf-8'),
          indent=1, ensure_ascii=False)
print('\nsaved _probe_49p.json')