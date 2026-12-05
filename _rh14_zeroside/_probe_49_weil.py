# -*- coding: utf-8 -*-
"""
49 号探针（第一步）：Weil 泛函的可计算形式

目标：把 RH 写成一条二次型的非负性
    RH  <=>  对一切 g，  W(g) := sum_rho |g^(gamma_rho)|^2 >= 0
并把 W(g) 的一条可计算表达式跑通。

本探针只做"一次性"(单侧)那一半的校验，因为自相关那一半卡在 x=1 的奇点上
（见正文第 3 节）。单侧形式为

    sum_rho g^(gamma_rho) = g^(i/2) - sum_n Lambda(n) n^{-1/2} g(log n)
                            + int_R e^{-u/2} g(u) / (e^{2u} - 1) du

它由已验证的 psi 恒等式
    psi(x) - x = -sum_rho x^rho/rho - log2pi - (1/2) log(1 - x^{-2})
在 x>1 上积分得到。用它来测:极点项与素数和项的相互抵消规模。
"""
import json
import math
import numpy as np

U0_LIST = [4.0, 6.0, 8.0, 10.0]
SIG_LIST = [0.30, 0.50, 0.80]
ZERO_FILE = r'C:\proj2\_rh14_zeroside\_probe_47_gammas.json'


def sieve_lambda(nmax):
    """返回 Lambda(n) 数组（下标 1..nmax）。"""
    lam = np.zeros(nmax + 1, dtype=float)
    spf = np.zeros(nmax + 1, dtype=np.int64)
    for i in range(2, nmax + 1):
        if spf[i] == 0:
            for j in range(i, nmax + 1, i):
                if spf[j] == 0:
                    spf[j] = i
    for n in range(2, nmax + 1):
        p = spf[n]
        m = n
        while m % p == 0:
            m //= p
        if m == 1:
            lam[n] = math.log(p)
    return lam


def gfun(u, u0, sig):
    return np.exp(-((u - u0) ** 2) / (2.0 * sig ** 2))


def ghat_abs2(t, sig):
    """|g^(t)|^2 = 2*pi*sig^2 * exp(-sig^2 t^2)"""
    return 2.0 * math.pi * sig ** 2 * math.exp(-(sig ** 2) * t ** 2)


def ghat_at_i_half(u0, sig):
    """g^(i/2) = int g(u) e^{u/2} du = e^{u0/2} sqrt(2 pi) sig exp(sig^2/8)"""
    return math.exp(u0 / 2.0) * math.sqrt(2.0 * math.pi) * sig * math.exp(sig ** 2 / 8.0)


def arch_integral(u0, sig):
    """int e^{-u/2} g(u) / (e^{2u}-1) du。
    核在 u=0 有单极点；g 支撑若触及 u=0（即 x=1），积分发散 —— 这正是判据。
    返回 (值, 是否触及 x=1)。
    """
    lo = u0 - 12 * sig
    hi = u0 + 12 * sig
    crosses = lo <= 1e-3
    lo = max(lo, 1e-3)
    u = np.linspace(lo, hi, 400001)
    k = np.exp(-u / 2.0) / np.expm1(2.0 * u)
    return float(np.trapezoid(gfun(u, u0, sig) * k, u)), crosses


def main():
    zeros = json.load(open(ZERO_FILE, encoding='utf-8'))
    gammas = np.array([float(z) for z in zeros])
    print('zeros loaded: %d, gamma_max = %.6f' % (len(gammas), gammas.max()))

    rows = []
    for u0 in U0_LIST:
        for sig in SIG_LIST:
            nmax = int(math.exp(u0 + 6 * sig)) + 10
            lam = sieve_lambda(nmax)
            n = np.arange(2, nmax + 1)
            logn = np.log(n)
            w = gfun(logn, u0, sig)
            prime_sum = float(np.sum(lam[2:] * n ** (-0.5) * w))
            pole = ghat_at_i_half(u0, sig)
            arch, crosses = arch_integral(u0, sig)
            # 零点侧：单侧形式里是 sum g^(gamma)，g 实偶 -> g^(gamma) 实
            gvals = math.sqrt(2.0 * math.pi) * sig * np.exp(-0.5 * sig ** 2 * gammas ** 2)
            zsum = 2.0 * float(np.sum(gvals))
            resid = pole - prime_sum + arch - zsum
            rows.append({
                'u0': u0, 'sigma': sig, 'nmax': nmax,
                'pole': pole, 'prime_sum': prime_sum, 'arch': arch,
                'zero_sum': zsum, 'resid': resid,
                'crosses_x1': bool(crosses),
                'rel_cancel': (pole - prime_sum) / pole,
                'signal_over_pole': zsum / pole,
                'resid_over_pole': resid / pole,
            })
            print('u0=%5.1f sig=%.2f nmax=%7d  触 x=1:%-3s  pole=%12.6f  '
                  'prime=%12.6f  zero=%9.2e  resid=%9.2e  resid/pole=%.2e'
                  % (u0, sig, nmax, 'yes' if crosses else 'no', pole,
                     prime_sum, zsum, resid, resid / pole))

    json.dump(rows, open(r'C:\proj2\_rh14_zeroside\_probe_49_weil.json', 'w',
                         encoding='utf-8'), ensure_ascii=False, indent=1)
    print('saved _probe_49_weil.json')


if __name__ == '__main__':
    main()