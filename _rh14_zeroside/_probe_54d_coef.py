# -*- coding: utf-8 -*-
import numpy as np

for a in [0.20, 0.30, 0.346]:
    L, N = 20.0, 1 << 15
    du = 2 * L / N
    u = (np.arange(N) - N // 2) * du
    w = np.where(np.abs(u) <= a, (1 - (u / a) ** 2) ** 2, 0.0)
    eu = np.exp(u / 2)
    M = [np.trapz(w * u ** k, dx=du) for k in range(3)]
    E = [np.trapz(w * u ** k * eu, dx=du) for k in range(3)]
    A = np.array([[M[0], M[1]], [E[0], E[1]]])
    b = np.array([-M[2], -E[2]])
    c0, c1 = np.linalg.solve(A, b)
    g = w * (c0 + c1 * u + u * u)
    # roots of the quadratic inside support
    r = np.roots([1.0, c1, c0])
    r = [x.real for x in r if abs(x.imag) < 1e-9 and abs(x.real) < a]
    print('a=%.3f  c0=%+.6f  c1=%+.6f  roots in (-a,a): %s'
          % (a, c0, c1, ['%.4f' % x for x in sorted(r)]))
    print('        int g=%.2e  int g e^{u/2}=%.2e  ||g||2=%.6f'
          % (np.trapz(g, dx=du), np.trapz(g * eu, dx=du), np.sqrt(np.trapz(g ** 2, dx=du))))
    print('        g min=%.4f max=%.4f' % (g.min(), g.max()))