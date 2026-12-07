# -*- coding: utf-8 -*-
"""57h: diagnose WHERE the N=27 collapse comes from.
   print b_n sequence + cancellation ratio per step."""
import json
import mpmath as mp
import numpy as np

mp.mp.dps = 1000
p = [mp.mpf(s) for s in json.load(open(r'C:\proj2\_rh14_zeroside\_probe_57_p_n30.json'))]
Y1 = mp.mpf(1) / mp.mpf('14.1347251417346937904572519835624702707842571156992431756855674601499634298092567649490103931715610') ** 2
N = 30
m = [mp.re(p[j] / (p[0] * Y1 ** j)) for j in range(2 * N)]

print('j     p_j              m_j')
for j in range(0, 60, 6):
    print('%2d  %s   %s' % (j + 1, mp.nstr(p[j], 8), mp.nstr(m[j], 8)))

Ps = []
for n in range(N):
    if n == 0:
        Ps.append([mp.mpf(1)])
        continue
    A = mp.matrix(n, n)
    rhs = mp.matrix(n, 1)
    for k in range(n):
        for j2 in range(n):
            A[k, j2] = m[j2 + k]
        rhs[k] = -m[n + k]
    c = mp.lu_solve(A, rhs)
    Ps.append([c[j2] for j2 in range(n)] + [mp.mpf(1)])

print('\n n   norm2_n            |terms| max       cancellation    b_n')
prev = None
for n in range(N):
    c = Ps[n]
    s = mp.mpf(0)
    abssum = mp.mpf(0)
    for i in range(n + 1):
        for j2 in range(n + 1):
            t = c[i] * c[j2] * m[i + j2]
            s += t
            abssum += abs(t)
    canc = abssum / abs(s) if s != 0 else mp.inf
    if n == 0:
        bstr = '-'
    else:
        if prev is not None and prev > 0 and s > 0:
            bval = mp.sqrt(s / prev)
            bstr = mp.nstr(bval, 8)
        else:
            bstr = 'BAD(sign)'
    print(' %2d  %s  %s  %s  %s' % (n, mp.nstr(s, 10), mp.nstr(abssum, 6),
                                    mp.nstr(canc, 6), bstr))
    prev = s

print('\n--- coefficient magnitude in P_n (n=25,26,27) ---')
for n in [25, 26, 27]:
    if n < len(Ps):
        cm = Ps[n]
        print(' n=%d  max|c_i|=%s   c_0=%s  c_n-1=%s' %
              (n, mp.nstr(max(abs(x) for x in cm), 6), mp.nstr(cm[0], 6), mp.nstr(cm[-2] if n > 1 else 0, 6)))