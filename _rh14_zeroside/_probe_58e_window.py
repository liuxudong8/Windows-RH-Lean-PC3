# -*- coding: utf-8 -*-
"""58e: 单尺度高斯的傅里叶对偶互斥窗口。
zero_side = sum_gamma |fhat|^2 = 2*pi*s^2 * sum exp(-s^2 gamma^2)
prime     = sum_n Lambda(n)/sqrt(n) * h(log n), h(u)=s*sqrt(pi)exp(-u^2/(4s^2))
"""
import json
import math

gammas = [float(x) for x in json.load(open(r'C:\proj2\_rh14_zeroside\_probe_47_gammas.json')) if float(x) > 0]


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
        m = n // p
        if m % p == 0:
            lam[n] = lam[m]
        elif m == 1:
            lam[n] = math.log(p)
        else:
            lam[n] = 0.0
    return lam


lam = sieve_lambda(200000)

print(' sigma    pole      zero_side   zero/pole    prime     prime/pole   fhat(g1)')
for sg in (0.04, 0.06, 0.08, 0.10, 0.12, 0.15, 0.20, 0.25, 0.30, 0.35, 0.45):
    pole = 2 * math.pi * sg * sg * math.exp(sg * sg / 4.0)
    zs = 2 * math.pi * sg * sg * sum(math.exp(-sg * sg * g * g) for g in gammas)
    pr = 0.0
    for n in range(2, 200001):
        if lam[n]:
            u = math.log(n)
            pr += lam[n] / math.sqrt(n) * sg * math.sqrt(math.pi) * math.exp(-u * u / (4 * sg * sg))
    fg = sg * math.sqrt(2 * math.pi) * math.exp(-sg * sg * 14.1347 ** 2 / 2.0)
    print('%.2f  %9.4f  %11.4e  %10.3e  %9.5f  %10.3e  %10.3e'
          % (sg, pole, zs, zs / pole, pr, pr / pole, fg))