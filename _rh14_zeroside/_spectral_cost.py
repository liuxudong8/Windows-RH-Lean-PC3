# -*- coding: utf-8 -*-
"""谱流路线的成本阶估算"""
import math

def Nzeros(T):
    """零点数 N(T) ~ T/(2pi) log(T/(2pi))"""
    return T / (2 * math.pi) * math.log(T / (2 * math.pi))

def scan_cost(T):
    """路 A：沿 t 扫描，步长 = 半个零点间距，单点用 Riemann-Siegel"""
    N = Nzeros(T)
    samples = 2 * N                      # 每零点两个采样
    per = math.sqrt(T / (2 * math.pi))   # RS 项数
    return samples * per, samples, per

def toeplitz_ops(T):
    """路 B：一次 n x n Toeplitz 指标，n ~ N(T)，FFT 加速到 n log^2 n"""
    n = Nzeros(T)
    return n * math.log2(n) ** 2, n

def baseline(T):
    """Odlyzko-Schoenhage 基准，取 T (log T)^3"""
    return T * math.log2(T) ** 3

print('%8s %14s %14s %14s %14s %14s %10s' % (
    'log10T', 'N(T)', 'A_samples', 'A_cost', 'B_ops', 'baseline', 'A/base'))
rows = []
for e in range(6, 25, 3):
    T = 10.0 ** e
    A, s, per = scan_cost(T)
    B, n = toeplitz_ops(T)
    base = baseline(T)
    rows.append((e, T, Nzeros(T), A, B, base))
    print('%8d %14.3e %14.3e %14.3e %14.3e %14.3e %10.2e' % (
        e, Nzeros(T), s, A, B, base, A / base))

print()
print('精度位数需求（det T_n 绕转判定）：P ~ n = N(T)')
for e in range(6, 25, 3):
    T = 10.0 ** e
    n = Nzeros(T)
    print('  log10T=%2d   P ~ %.3e 位   (双精度 53 位 / 可行上限约 1e7 位)' % (e, n))

import json
with open(r'C:\proj2\_rh14_zeroside\_spectral_cost.json', 'w', encoding='utf-8') as f:
    json.dump([[r[0], r[2], r[3], r[4], r[5]] for r in rows], f)
print('json saved')