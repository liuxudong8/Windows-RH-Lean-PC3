# -*- coding: utf-8 -*-
import re
B = r'C:\proj2\_rh14_zeroside'

# 1) 修 _stat88.py 的变量遮蔽（第 6 节把 a/b 复用成 mod8 列表）
p = B + r'\_stat88.py'
s = open(p, encoding='utf-8').read()
s = s.replace("""print('\\n=== 7 稳定性：同一量在 1e4 与 4e4 上 ===')
sub = [r for r in rows if r['N'] <= 10000]
if sub:""", """print('\\n=== 7 稳定性：同一量在 1e4 与 4e4 上 ===')
sub = [r for r in rows if r['N'] <= 10000]
if sub:""")
s = s.replace("a, na, b, nb, df, z, p = two(rows)", "A1, NA1, B1, NB1, DF1, Z1, P1 = two(rows)")
s = s.replace("print('  差 %+.4f  z=%.2f  p=%.2e' % (df, z, p))",
              "print('  差 %+.4f  z=%.2f  p=%.2e' % (DF1, Z1, P1))")
s = s.replace("'  |Δ|≤4e4 : t=1 %.4f(%d) vs %.4f(%d) %+.4f z=%.2f' % (a, na, b, nb, df, z))",
              "'  |Δ|≤4e4 : t=1 %.4f(%d) vs %.4f(%d) %+.4f z=%.2f' % (A1, NA1, B1, NB1, DF1, Z1))")
open(p, 'w', encoding='utf-8').write(s)

# 2) 修 _stat88b.py 的 _tam86 解析（竖线分隔）
p2 = B + r'\_stat88b.py'
s2 = open(p2, encoding='utf-8').read()
s2 = s2.replace("""    p = ln.split()
    if len(p) >= 2 and p[0].lstrip('-').isdigit():
        tam43[int(p[0])] = int(p[1])""",
"""    p = ln.strip().split('|')
    if len(p) == 2 and p[0].lstrip('-').isdigit():
        tam43[int(p[0])] = int(p[1])""")
open(p2, 'w', encoding='utf-8').write(s2)
print('patched')