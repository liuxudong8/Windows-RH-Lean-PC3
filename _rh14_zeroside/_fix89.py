# -*- coding: utf-8 -*-
import io
p = r'C:\proj2\_rh14_zeroside\_build_89.py'
s = io.open(p, encoding='utf-8').read()
reps = [
    ('∏_{p|Δ} ε_p', '∏ε_p（p|Δ）'),
    ('∏_{p|NΔ} c_p', '∏cp（p|NΔ）'),
    ('∏_p ε_p', '∏εp'),
    ('ε_∞', 'ε∞'),
    ('w_∞', 'w∞'),
    ('ε_p', 'εp'),
    ('c_p', 'cp'),
    ('[r_lower, s_upper, ...]', '（下界、上界、其余分量）'),
]
for a, b in reps:
    s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(s)
for a, _ in reps:
    print(a, '->', s.count(a))