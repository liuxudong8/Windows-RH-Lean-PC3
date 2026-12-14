# -*- coding: utf-8 -*-
import io
h = io.open(r'C:\proj2\_rh14_zeroside\_head98.py', encoding='utf-8').read()
b = io.open(r'C:\proj2\_rh14_zeroside\_body98.py', encoding='utf-8').read()
exec(compile(h + "\n" + b, 'build98', 'exec'))
doc.save(OUT)
print('saved', OUT)
