# -*- coding: utf-8 -*-
import io
h = io.open(r'C:\proj2\_rh14_zeroside\_head97.py', encoding='utf-8').read()
b = io.open(r'C:\proj2\_rh14_zeroside\_body97.py', encoding='utf-8').read()
exec(compile(h + "\n" + b, 'build97', 'exec'))
doc.save(OUT)
print('saved', OUT)
