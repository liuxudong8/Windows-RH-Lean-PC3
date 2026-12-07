# -*- coding: utf-8 -*-
"""60d: H_t 的零点，K 加大，看 t=0 能否回到 gamma_k^2。"""
import json
import os
import time
import mpmath as mp

mp.mp.dps = 80
BASE = r'C:\proj2\_rh14_zeroside'
K = 46

d = json.load(open(os.path.join(BASE, '_probe_57_p_n50.json'), encoding='utf-8'))
if isinstance(d, dict):
    for key in ('p', 'pj', 'p_j', 'coeffs', 'moments'):
        if key in d:
            d = d[key]
            break
p = [mp.mpf(str(x)) for x in d]
P = [mp.mpf(0)] + p
JD = len(P) - 1

S = [mp.mpf(1)]
for k in range(1, min(JD, 92) + 1):
    acc = mp.mpf(0)
    for j in range(1, k + 1):
        acc += (-P[j]) * S[k - j]
    S.append(acc / k)


def build_C(t, nmax):
    C = []
    for k in range(nmax + 1):
        acc = mp.mpf(0)
        for j in range(0, min(JD, len(S) - 1) - k + 1):
            acc += ((-1) ** j) * (t ** j) / mp.factorial(j) \
                   * mp.factorial(2 * k + 2 * j) / mp.factorial(2 * k) * S[k + j]
        C.append(acc)
    return C


GAMMAS = [14.13472514173469379, 21.02203963877155499, 25.01085758014568876,
          30.42487612585951321, 32.93506158773918969, 37.58617815882567126,
          40.91871901214749519, 43.32707328091499952, 48.00515088116715973,
          49.77383247767230218]

for tv in [0.0, 0.2]:
    t = mp.mpf(str(tv))
    C = build_C(t, K)
    c0 = C[0]
    poly = [C[k] / c0 for k in range(K + 1)]
    t0 = time.time()
    try:
        roots = mp.polyroots(poly, maxsteps=400, extraprec=600)
    except Exception as e:
        print('t=%.2f polynomial roots FAIL: %s' % (tv, e))
        continue
    print('\nt = %.1f   (%d roots, %.1f s)' % (tv, len(roots), time.time() - t0))
    roots = sorted(roots, key=lambda r: abs(r))
    # 只看较大的、接近 gamma^2 的根
    big = [r for r in roots if abs(r) > 20]
    big.sort(key=lambda r: float(mp.re(r)))
    print('   k     Re(y)             |Im(y)|          gamma_k^2')
    for i in range(min(len(big), 10)):
        r = big[i]
        print('  %2d  %18.10f  %12.4e   %12.4f'
              % (i + 1, float(mp.re(r)), float(abs(mp.im(r))), GAMMAS[i] ** 2 if i < 10 else float('nan')))
    maxrel = max(float(abs(mp.im(r)) / abs(r)) for r in big) if big else 0.0
    print('  roots with |y|>20: %d ; max |Im|/|y| = %.3e' % (len(big), maxrel))