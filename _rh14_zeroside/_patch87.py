# -*- coding: utf-8 -*-
p = r'C:\proj2\_rh14_zeroside\_build_87.py'
s = open(p, encoding='utf-8').read()
pairs = [
 ('tam = 1 这一层两百年都是 1.000', 'tam = 1 这一层两段都是 1.000'),
 ('墙钟 14 / 187 / 307 / 445 秒', '墙钟 57 / 187 / 307 / 445 秒'),
 ('[\'43a1（抽样）\', \'54\', \'0\', \'−121\']', '[\'43a1（抽样）\', \'54\', \'0\', \'−120\']'),
]
for a, b in pairs:
    if a not in s:
        print('MISS:', a[:30])
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)
print('patched')