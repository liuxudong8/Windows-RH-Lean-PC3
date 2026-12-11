# -*- coding: utf-8 -*-
import io
p = r'C:\proj2\_rh14_zeroside\_probe91a.py'
s = io.open(p, encoding='utf-8').read()
s = s.replace('if len(q) < 5: continue', 'if len(q) < 4: continue')
io.open(p, 'w', encoding='utf-8').write(s)
print('patched')