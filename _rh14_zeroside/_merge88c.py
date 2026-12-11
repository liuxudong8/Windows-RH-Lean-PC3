# -*- coding: utf-8 -*-
"""合并 88c 的 43a1 / 89a1 数据"""
import glob
B = r'C:\proj2\_rh14_zeroside'
for tag in ('43', '89'):
    rows = {}
    for fn in sorted(glob.glob(B + r'\_c88%s_*.res' % tag)):
        for ln in open(fn, encoding='utf-8', errors='ignore'):
            f = ln.strip().split('|')
            if len(f) != 5:
                continue
            rows[int(f[0])] = ln.strip()
    out = B + r'\_c88%s_all.res' % tag
    with open(out, 'w', encoding='utf-8') as fh:
        for d in sorted(rows):
            fh.write(rows[d] + '\n')
    n0 = sum(1 for v in rows.values() if v.split('|')[1] == '0')
    print(tag, len(rows), 'L=0', n0)