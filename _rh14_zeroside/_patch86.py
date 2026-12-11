# -*- coding: utf-8 -*-
p = r'C:\proj2\_rh14_zeroside\_build_86.py'
s = open(p, encoding='utf-8').read()

helpers = '''

SUP = {'0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴',
       '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹', '-': '⁻'}


def num(x, nd=4):
    return ('%+.*f' % (nd, x)).replace('-', '−')


def fmtp(pv):
    if pv <= 0:
        return '0'
    m, e = ('%.1e' % pv).split('e')
    return '%s×10%s' % (m, ''.join(SUP[ch] for ch in str(int(e))))

'''
anchor = '# ---------------- 43a1 ----------------'
assert anchor in s
s = s.replace(anchor, helpers + '\n' + anchor, 1)

subs = [
 # 表 2
 ("""t2_.append(['89a1', str(m1), '%.4f' % pb1, str(m2), '%.4f' % pb2, '%+.4f' % dB, '%.2f' % zB, '%.1e' % pB])
t2_.append(['43a1', str(n1), '%.4f' % pa1, str(n2), '%.4f' % pa2, '%+.4f' % dA, '%.2f' % zA, '%.1e' % pA])""",
  """t2_.append(['89a1', str(m1), '%.4f' % pb1, str(m2), '%.4f' % pb2, num(dB), '%.2f' % zB, fmtp(pB)])
t2_.append(['43a1', str(n1), '%.4f' % pa1, str(n2), '%.4f' % pa2, num(dA), '%.2f' % zA, fmtp(pA)])"""),
 # 表 3
 ("""str(a2), '%.3f' % q2, '%+.3f' % (q1 - q2)]""",
  """str(a2), '%.3f' % q2, num(q1 - q2, 3)]"""),
 # 表 4
 ("""'%+.3f' % (p1_ - p2_), '%.2f' % z, '%.1e' % chi2_sf(z * z, 1)])""",
  """num(p1_ - p2_, 3), '%.2f' % z, fmtp(chi2_sf(z * z, 1))])"""),
 # 表 7
 ("""t6_.append([lab, '%.3f (%d)' % (a, na), '%.3f (%d)' % (b, nb), '%+.3f' % (a - b),
                '%.2f' % z, '%.4f' % chi2_sf(z * z, 1)])""",
  """t6_.append([lab, '%.3f (%d)' % (a, na), '%.3f (%d)' % (b, nb), num(a - b, 3),
                '%.2f' % z, '%.4f' % chi2_sf(z * z, 1)])"""),
 # 正文：判据结果
 ("""para('43a1 给 %.4f 对 %.4f，差 %+.4f，z = %.2f，p = %.1e。89a1 是 %.4f 对 %.4f，差 %+.4f。两条曲线的 t = 1 之差点到 0.003，t ≥ 2 之差 0.020。'
     % (pa1, pa2, dA, zA, pA, pb1, pb2, dB))""",
  """para('43a1 给 %.4f 对 %.4f，差 %s，z = %.2f，p = %s。89a1 是 %.4f 对 %.4f，差 %s。两条曲线的 t = 1 之差点到 0.003，t ≥ 2 之差 0.020。89a1 此行用的是全样本（t ≥ 2 共 1060 行），比 85 号那个 |Δ| ≤ 10⁴ 的 1328 行子样本更宽，所以 z 更大。'
     % (pa1, pa2, num(dA), zA, fmtp(pA), pb1, pb2, num(dB)))"""),
 # MH 那句
 ("""para('MH 合并 OR = %.3f，chi² = %.2f，z = %.2f，p = %.1e。89a1 上的同口径是 OR = 0.177、p = 6.4e−9。两条曲线、两组独立数据、同一方向、同一幅度。' % (OR, MHZ ** 2, MHZ, MHP))""",
  """para('MH 合并 OR = %.3f，chi² = %.2f，z = %.2f，p = %s。89a1 上的同口径是 OR = 0.177、p = 6.4×10⁻⁹。两条曲线、两组独立数据、同一方向、同一幅度。' % (OR, MHZ ** 2, MHZ, fmtp(MHP)))"""),
 # Sa 笔误
 ('如果 Sa 的奇偶与 tam 的 2-进结构挂钩', '如果 Sha 的奇偶与 tam 的 2-进结构挂钩'),
 # 0.05 -> 0.07
 ('两条曲线在三个格子上的差都在 0.05 以内', '两条曲线在三个格子上的差最大 0.07'),
 # 结论第二
 ("差 −0.187，z = −5.67，p = 1.4e−8。", "差 −0.187，z = −5.67，p = 1.4×10⁻⁸。"),
]
for a, b in subs:
    if a not in s:
        print('MISS:', a[:50])
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)
print('patched')