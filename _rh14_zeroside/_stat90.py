# -*- coding: utf-8 -*-
"""90 号统计：nCv = dim Sel2 与解码奇偶、s、格子的对齐"""
import os, glob, re
from collections import Counter, defaultdict
B = r'C:\proj2\_rh14_zeroside'

def tag_of(fn):
    b = os.path.basename(fn)
    if '_c8843' in b: return '43'
    if '_c8889' in b: return '89'
    if re.match(r'_c88_', b): return '37'
    m = re.search(r'_c89[bc]?(\d\d)_', b); return m.group(1) if m else None

D, S, N = {}, {}, {}
for fn in glob.glob(os.path.join(B, '_c88*_all.res')):
    t = tag_of(fn)
    for line in open(fn, encoding='utf-8', errors='ignore'):
        q = line.strip().split('|')
        if len(q) >= 5:
            try: D[(t, int(q[0]))] = (int(q[1]), int(q[2]), int(q[3]))
            except: pass
for fn in glob.glob(os.path.join(B, '_c89b??_*.res')):
    t = tag_of(fn)
    for line in open(fn, encoding='utf-8', errors='ignore'):
        q = line.strip().split('|')
        if len(q) >= 3:
            try: S[(t, int(q[0]))] = int(q[2])
            except: pass
for line in open(B + r'\_c90_all.res', encoding='utf-8'):
    q = line.strip().split('|')
    try: N[(q[0], int(q[1]))] = int(q[2])
    except: pass

def v2n(x):
    x = abs(int(x)); k = 0
    while x and x % 2 == 0: x //= 2; k += 1
    return k

valid = [k for k in D if D[k][2] > 0 and k in N]
print('valid & covered:', len(valid), ' of valid', sum(1 for k in D if D[k][2] > 0))
ph = [k for k in D if D[k][2] == 0 and k in N]
print('placeholder:', len(ph), 'nCv dist', dict(Counter(N[k] for k in ph)))

print('\n[N, v2(#Sha)] 仅有效行')
c = Counter((N[k], 2 * v2n(D[k][2])) for k in valid)
for n_ in sorted({x[0] for x in c}):
    row = {x[1]: v for x, v in c.items() if x[0] == n_}
    print('  nCv=%d  n=%4d  %s' % (n_, sum(row.values()), dict(sorted(row.items()))))

print('\n一致性：nCv=2 <=> #Sha 偶')
agree = sum(1 for k in valid if (N[k] >= 2) == (abs(D[k][2]) % 2 == 0))
print('  %d / %d = %.4f' % (agree, len(valid), agree / len(valid)))
bad = [k for k in valid if (N[k] >= 2) != (abs(D[k][2]) % 2 == 0)]
print('  不一致行:', len(bad), bad[:10])

print('\n[N, s]')
c2 = Counter((N[k], S.get(k)) for k in valid)
for key in sorted(c2, key=str): print('  ', key, c2[key])

print('\n五确定性格子 / 关键格的 nCv')
cell = defaultdict(list)
for k in valid:
    t, d = k
    cell[(t, min(v2n(d), 3), D[k][1])].append(N[k])
for key in sorted(cell):
    lst = cell[key]
    if len(lst) < 60: continue
    cnt = Counter(lst)
    det = set(cnt) == {0}
    print('  %s (v2=%d,tam=%d) n=%4d nCv=%s%s' % (key[0], key[1], key[2], len(lst),
          dict(sorted(cnt.items())), '  [确定性]' if det else ''))