# -*- coding: utf-8 -*-
import os, io
from collections import Counter
B = r'C:\proj2\_rh14_zeroside'

new = [l.strip().split('|') for l in io.open(os.path.join(B, '_c97_all.res'), encoding='utf-8') if l.strip()]
print('new rows', len(new), 'field lens', Counter(len(r) for r in new))

def F(s):
    try:
        return float(s.replace(' ', '').replace('E', 'e'))
    except Exception:
        return 0.0

R97 = {}
for r in new:
    R97[(r[0], int(r[1]))] = r

old = {}
for l in io.open(os.path.join(B, '_c92_all.res'), encoding='utf-8'):
    q = l.strip().split('|')
    if len(q) >= 8:
        old[('37', int(q[1]))] = q
for l in io.open(os.path.join(B, '_c94_all.res'), encoding='utf-8'):
    q = l.strip().split('|')
    if len(q) >= 8:
        old[('67', int(q[0]))] = q

print('old rows', len(old))
print('status', dict(Counter(r[11] for r in new)))
print('rank col', dict(Counter(r[2] for r in new)))
print('np col', dict(Counter(r[3] for r in new)))
print('draws dist (OK only)', dict(sorted(Counter(int(r[8]) for r in new if r[11] == 'OK').items())))
print('h3 all-zero?', sum(1 for r in new if r[11] == 'OK' and r[9] == '0'), '/', sum(1 for r in new if r[11] == 'OK'))

worst = max(abs(F(r[7])) for r in new if r[11] == 'OK')
print('max |res|', worst)

# 旧表：m 与 sha
def old_m(key):
    q = old.get(key)
    if not q: return None, None
    m = int(q[6]); res = F(q[7])
    return m, m * m + res

changed = []
for key, r in R97.items():
    if r[11] != 'OK': continue
    om, sha = old_m(key)
    if om is None: continue
    nm = int(r[6])
    if om != nm:
        changed.append((key, om, sha, nm, F(r[7]), int(r[8]), r[9]))
print('')
print('m changed rows:', len(changed))
for c in sorted(changed, key=lambda x: (x[0][0], abs(x[0][1]))):
    print('  %s d=%-8d old m=%d (m^2=%.6f)  new m=%d  res=%.2e  draws=%d  h3=%s'
          % (c[0][0], c[0][1], c[1], c[2], c[3], c[4], c[5], c[6]))

# 新解码出来的行（旧表 m<0 或缺失）
newly = []
for key, r in R97.items():
    if r[11] != 'OK': continue
    om, sha = old_m(key)
    if om is None or om < 0:
        newly.append((key, int(r[6]), int(r[8]), r[9]))
print('')
print('newly decoded (old m<0 or missing):', len(newly))
for x in sorted(newly, key=lambda y: (y[0][0], abs(y[0][1])))[:40]:
    print('  %s d=%d  m=%d draws=%d h3=%s' % (x[0][0], x[0][1], int(x[1]), int(x[2]), x[3]))

print('')
print('non-integral m^2 rows (|res|>0.01):')
for key, r in sorted(R97.items()):
    if r[11] == 'OK' and abs(F(r[7])) > 0.01:
        print('  %s d=%d m=%s res=%s draws=%s h3=%s h5=%s' % (key[0], key[1], r[6], r[7], r[8], r[9], r[10]))

print('')
for tag in ('37', '67'):
    sub = [r for r in new if r[0] == tag]
    ok = [r for r in sub if r[11] == 'OK']
    print(tag, 'n=%d OK=%d' % (len(sub), len(ok)), 'draws>=2:', sum(1 for r in ok if int(r[8]) >= 2),
          'max draws', max([int(r[8]) for r in ok], default=0))

# 旧表覆盖对照
print('')
print('旧表行数 37:', sum(1 for k in old if k[0] == '37'), ' 67:', sum(1 for k in old if k[0] == '67'))


