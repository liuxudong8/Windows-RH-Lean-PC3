# -*- coding: utf-8 -*-
"""58: Delta(T) = N_RvM(T) - N_Xi(T): asymptote error vs exact count, and scale at 1e13."""
import json
import mpmath as mp

mp.mp.dps = 30
gam = [mp.mpf(s) for s in json.load(open(r'C:\proj2\_rh14_zeroside\_probe_47_gammas.json'))]


def N_exact(T):
    return sum(1 for g in gam if g <= T)


def N_asy(T):
    x = T / (2 * mp.pi)
    return x * mp.log(x) - x + mp.mpf(7) / 8


print(' T          N_exact   N_asym    diff')
for T in [20, 50, 84, 100, 150, 200, 300, 500, 811]:
    ne = N_exact(T)
    na = N_asy(T)
    print('%6d  %6d   %8.3f  %7.3f' % (T, ne, na, na - ne))

print('\n--- count check at the 22nd node ---')
print('gamma_22 =', mp.nstr(gam[21], 12), ' N_exact =', N_exact(gam[21]), ' N_asy =', mp.nstr(N_asy(gam[21]), 8))

print('\n--- scale at T = 1e13 ---')
T = mp.mpf('1e13')
N = N_asy(T)
print('N(1e13) =', mp.nstr(N, 8))
print('orders needed ~ 2.3N =', mp.nstr(mp.mpf('2.3') * N, 6))
print('moments      =', mp.nstr(mp.mpf('4.6') * N, 6))
print('digits 4.2n  =', mp.nstr(mp.mpf('4.2') * mp.mpf('2.3') * N, 6))
print('flops N^3    = 1e%d' % int(mp.floor(3 * mp.log10(mp.mpf('2.3') * N))))
print('years at 1e18 flops/s = 1e%d' % int(mp.floor(3 * mp.log10(mp.mpf('2.3') * N) - 18 - mp.log10(mp.mpf('3.15e7')))))

print('\n--- how many nodes we actually have ---')
for N_ in (20, 25, 30, 40, 50):
    pass
print('N=50 -> 22 valid nodes, gamma_22 =', mp.nstr(gam[21], 10))
print('N(84) exact =', N_exact(84), ' N_asy(84) =', mp.nstr(N_asy(84), 6))