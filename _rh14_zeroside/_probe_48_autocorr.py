# -*- coding: utf-8 -*-
"""
48 号探针：Alpöge 格构造能否充当自相关（Gram 形式）

判据：一个双线性形式 B: U x U' -> L0 能充当自相关（即 T*T 的 Gram 形式），
必须同时满足
  (C1) 同一空间：两个槽吃同一个向量（diag 有定义）
  (C2) 阿基米德正性：B(y,y) >= 0，且仅在不该测的方向上取 0
  (C3) 在对角上逐项可算：diag 的值等于 |g^(rho)|^2 的那种单一符号量
  (C4) 锐利位：在 level 位 Lv_alpha 上也要非负

源稿给的两条是 (Val)/(III.108) 与 (Lat)/(III.109)。
本探针构造一个显式见证：满足 (Val) 与 (Lat)，但形式是不定的 —— 故 (C2) 不成立，
(Val)+(Lat) 推不出正性。
"""
import json
from fractions import Fraction

P = 5          # 工作素数
EW = 1         # e_w
SG = 3         # sg_alpha(w)，取正整数使条件非空
SCALE = P ** SG


def vp(a, p=P):
    """p 进赋值；0 返回 None 表示无穷。"""
    a = Fraction(a)
    if a == 0:
        return None
    n, d = a.numerator, a.denominator
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    while d % p == 0:
        d //= p
        k -= 1
    return k


def B(y, yy):
    """双曲形式 B(y,y') = 5^SG * (y1*y1' - y2*y2')。"""
    return SCALE * (y[0] * yy[0] - y[1] * yy[1])


# Λdiv = Z_p^2 的生成元；Gen_w = 标准基（R_w 的生成集）
Lambda_div = [(1, 0), (0, 1)]
Gen = [(1, 0), (0, 1)]

print('=== (Val) / III.108 逐项检查：y in Λdiv, y\' in Gen ===')
rows = []
ok_val = True
for y in Lambda_div:
    for yy in Gen:
        b = B(y, yy)
        v = vp(b)
        holds = (b == 0) or (v is not None and v >= EW * SG)
        ok_val = ok_val and holds
        rows.append({'y': y, 'y\'': yy, 'value': int(b),
                     'v_p': v, 'pass': bool(holds)})
        print('  y=%-6s y\'=%-6s B=%6d  v_p=%-5s  满足=%s'
              % (y, yy, b, v, holds))
print('  (Val) 全部通过:', ok_val)

print()
print('=== (Lat) / III.109 检查：lg(Λsrc/Λdiv) <= rk*_a * e_w * tau + io ===')
# 取 Λsrc = Λdiv（指数 1），rk = 2, rk* = 2, tau = 0, io = 0
lg_index = 0
rk = 2
rk_star = 2
tau = 0
io_w = 0
lhs = lg_index
rhs = rk_star * EW * tau + io_w
ok_lat = lhs <= rhs
print('  lg(Λsrc/Λdiv) = %d,  rhs = %d * %d * %d + %d = %d,  满足=%s'
      % (lhs, rk_star, EW, tau, io_w, rhs, ok_lat))

print()
print('=== 对角元（必须非负才能是 Gram）===')
diag = []
for y in Lambda_div:
    b = B(y, y)
    diag.append((y, int(b)))
    print('  B(%-6s,%-6s) = %6d' % (y, y, b))
e1 = (1, 1)     # e1+e2
e2 = (1, -1)    # e1-e2
print('  B(e1+e2, e1+e2) = %6d   <-- 各向同性向量' % B(e1, e1))
print('  B(e1-e2, e1-e2) = %6d' % B(e2, e2))
neg = [y for y, b in diag if b < 0]
iso = [y for y in [(1, 1), (1, -1), (2, 2)] if B(y, y) == 0]
print()
print('  对角出现负值:', neg)
print('  存在非零各向同性向量:', iso)
print('  => 非半正定 => 不是任何 T*T 的 Gram 形式')

print()
print('=== 结论 ===')
print('  (Val) 与 (Lat) 同时成立，形式仍不定。')
print('  原因：(Val) 是非阿基米德赋值语句，v_w 看不见符号；')
print('        把 B 换成 -B，(Val) 仍逐项成立，(Lat) 一字不改。')

# 对称性检查：-B 也满足
print()
print('=== 符号翻转不变性（(Val) 的盲点）===')
ok_minus = all((B(y, yy) == 0) or
               (vp(-B(y, yy)) is not None and vp(-B(y, yy)) >= EW * SG)
               for y in Lambda_div for yy in Gen)
print('  -B 同样满足 (Val):', ok_minus)

out = {
    'p': P, 'e_w': EW, 'sg': SG, 'scale': SCALE,
    'val_rows': rows, 'val_pass': bool(ok_val),
    'lat': {'lhs': lhs, 'rhs': rhs, 'rk': rk, 'rk_star': rk_star,
            'tau': tau, 'io': io_w, 'pass': bool(ok_lat)},
    'diag': [[list(y), b] for y, b in diag],
    'neg_diag': [list(y) for y in neg],
    'isotropic': [list(y) for y in iso],
    'neg_form_also_passes_val': bool(ok_minus),
}
with open(r'C:\proj2\_rh14_zeroside\_probe_48_autocorr.json', 'w',
          encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print()
print('saved _probe_48_autocorr.json')