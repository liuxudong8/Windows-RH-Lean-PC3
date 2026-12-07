# -*- coding: utf-8 -*-
import numpy as np
a = 0.33
L = 2 * a
N = 1 << 14
du = 2 * L / N
u = (np.arange(N) - N // 2) * du
gg = np.where(np.abs(u) <= a, (1 - (u / a) ** 2) ** 2, 0.0)

print('du =', du, ' u range', u[0], u[-1])
print('int g du  =', np.trapz(gg, dx=du), '  exact a*0.8127 =', a * 0.8127)
print('int g^2   =', np.trapz(gg ** 2, dx=du))

c = np.convolve(gg, gg)
print('len c', len(c), ' center N-1 =', N - 1, ' peak at', np.argmax(c))
h = c[N // 2: N // 2 + N] * du
print('h peak', h.max(), ' at index', np.argmax(h), ' (u=', u[np.argmax(h)], ')')
print('int h du =', np.trapz(h, dx=du), '  should be (int g)^2 =', np.trapz(gg, dx=du) ** 2)
print('h(0) approx', h[N // 2], '  should be int g^2 =', np.trapz(gg ** 2, dx=du))

pole = 2 * np.trapz(h * np.cosh(u / 2), dx=du)
print('pole raw =', pole)
print('2*int h =', 2 * np.trapz(h, dx=du))
print('mean cosh weight =', pole / (2 * np.trapz(h, dx=du)))

# check alignment: shift h by one to compare
h2 = c[N // 2 + 1: N // 2 + 1 + N] * du
print('int h (shifted) =', np.trapz(h2, dx=du))
print('pole (shifted) =', 2 * np.trapz(h2 * np.cosh(u / 2), dx=du))