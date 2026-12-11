# -*- coding: utf-8 -*-
"""合并 87（<=1e4）与 88（1e4..4e4）的 37a1 数据 -> _c88_all.res"""
import glob, os
B = r'C:\proj2\_rh14_zeroside'
rows = {}
files = sorted(glob.glob(B + r'\_c87_*.res')) + sorted(glob.glob(B + r'\_c88_*.res'))
raw = 0
for fn in files:
    for line in open(fn, encoding='utf-8', errors='ignore'):
        line = line.strip()
        if not line or line.startswith('#') or line.startswith('?'):
            continue
        p = line.split('|')
        if len(p) != 5:
            print('BAD', fn, line); continue
        d = int(p[0]); raw += 1
        if p[4] == 'L0':
            rows[d] = (0, 0, 0, 0)
        else:
            rows[d] = (int(p[1]), int(p[2]), int(p[3]), p[4])
out = B + r'\_c88_all.res'
with open(out, 'w', encoding='utf-8') as f:
    for d in sorted(rows):
        c, tam, cs, r = rows[d]
        f.write('%d|%d|%d|%d|%s\n' % (d, c, tam, cs, r))
n0 = sum(1 for v in rows.values() if v[0] == 0)
print('files', len(files), 'raw', raw, 'uniq', len(rows), 'L=0', n0, 'max|d|', max(-k for k in rows))