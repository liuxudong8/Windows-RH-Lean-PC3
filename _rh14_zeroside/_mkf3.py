# -*- coding: utf-8 -*-
# 生成 F3 的 d 列表：67a1 全部 140 行 + 37a1 每 5 行取 1
import io, os
B = r'C:\proj2\_rh14_zeroside'

ds67 = []
for line in io.open(os.path.join(B, '_c94_all.res'), encoding='utf-8'):
    q = line.strip().split('|')
    if len(q) == 8 and q[3] == '2' and q[1] == '2' and q[2] == '2':
        ds67.append(int(q[0]))

ds37 = []
rows = []
for line in io.open(os.path.join(B, '_c92_all.res'), encoding='utf-8'):
    q = line.strip().split('|')
    if len(q) == 8 and q[4] == '2':
        rows.append(int(q[1]))
rows.sort()
ds37 = rows[::5]

io.open(os.path.join(B, '_f3_ds67.txt'), 'w').write('\n'.join(str(x) for x in ds67) + '\n')
io.open(os.path.join(B, '_f3_ds37.txt'), 'w').write('\n'.join(str(x) for x in ds37) + '\n')
print('67a1:', len(ds67), ' 37a1 sample:', len(ds37), ' 合计:', len(ds67)+len(ds37))
print('67a1 head:', ds67[:5])
print('37a1 head:', ds37[:5])