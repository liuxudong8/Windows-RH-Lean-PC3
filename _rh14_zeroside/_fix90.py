# -*- coding: utf-8 -*-
import io
p = r'C:\proj2\_rh14_zeroside\_build_90.py'
s = io.open(p, encoding='utf-8').read()
old = '它是"Sha[2]=(Z/2)⁴"的唯一标本'
new = '它是 dim Sha[2]=4 的唯一标本'
print('found', s.count(old))
s = s.replace(old, new)
io.open(p, 'w', encoding='utf-8').write(s)