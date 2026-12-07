# -*- coding: utf-8 -*-
"""57k: independent cross-check of moments p_j against the 500-zero sum.
   p_j = (1/j) * sum_k gamma_k^{-2j};  dominated by gamma_1^{-2j}."""
import json
import mpmath as mp

mp.mp.dps = 260
p = [mp.mpf(s) for s in json.load(open(r'C:\proj2\_rh14_zeroside\_probe_57_p_n40.json'))]
gam = [mp.mpf(s) for s in json.load(open(r'C:\proj2\_rh14_zeroside\_probe_47_gammas.json'))]
print('zeros =', len(gam), ' last =', mp.nstr(gam[-1], 10))

print('\n j    p_j (DFT)              p_j (zeros)             rel.dev     |2nd term|')
for j in list(range(1, 13)) + list(range(15, 46, 3)):
    S = mp.mpf(0)
    S2 = mp.mpf(0)
    for k, g in enumerate(gam):
        t = g ** (-2 * j)
        S += t
        if k == 1:
            S2 = t
    pred = S / j
    act = p[j - 1]
    if pred == 0:
        continue
    rel = abs(act - pred) / abs(pred)
    print('%3d  %s  %s  %8.1e  %.1e'
          % (j, mp.nstr(act, 12), mp.nstr(pred, 12), float(rel),
             float(abs(S2 / S)) if S != 0 else 0))

# how good is gamma_1 alone at high j?
print('\n=== gamma_1-only prediction vs DFT ===')
g1 = gam[0]
for j in range(20, 46, 5):
    pred = g1 ** (-2 * j) / j
    act = p[j - 1]
    rel = abs(act - pred) / abs(pred)
    print(' j=%2d  rel.dev = %.2e   (pred=%.6e)' % (j, float(rel), float(pred)))