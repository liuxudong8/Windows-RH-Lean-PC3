# -*- coding: utf-8 -*-
"""57l: corrected cross-check p_j = sum_k gamma_k^{-2j}, extended to j=90."""
import json
import mpmath as mp

mp.mp.dps = 300
p = [mp.mpf(s) for s in json.load(open(r'C:\proj2\_rh14_zeroside\_probe_57_p_n40.json'))]
gam = [mp.mpf(s) for s in json.load(open(r'C:\proj2\_rh14_zeroside\_probe_47_gammas.json'))]

print(' j    p_j(DFT)              p_j(zeros)             rel.dev   trunc-tail')
for j in list(range(1, 13)) + list(range(15, 91, 5)):
    S = mp.mpf(0)
    for g in gam:
        S += g ** (-2 * j)
    act = p[j - 1]
    rel = abs(act - S) / abs(S) if S != 0 else mp.inf
    # tail estimate beyond gamma_500
    gmax = gam[-1]
    tail = mp.mpf(1) / (2 * mp.pi * gmax ** (2 * j - 1)) * mp.log(gmax / (2 * mp.pi))
    print('%3d  %s  %s  %8.1e  %.1e'
          % (j, mp.nstr(act, 10), mp.nstr(S, 10), float(rel), float(tail / S) if S != 0 else 0))