# -*- coding: utf-8 -*-
import os, io
from collections import Counter
B = r'C:\proj2\_rh14_zeroside'

def F(s):
    try:
        return float(s.replace(' ', '').replace('E', 'e'))
    except Exception:
        return 0.0

new = [l.strip().split('|') for l in io.open(os.path.join(B, '_c97b_all.res'), encoding='utf-8') if l.strip()]
print('rows', len(new), 'fields', Counter(len(r) for r in new))

old = {}
for l in io.open(os.path.join(B, '_c92_all.res'), encoding='utf-8'):
    q = l.strip().split('|')
    if len(q) >= 8:
        old[('37', int(q[1]))] = q
for l in io.open(os.path.join(B, '_c94_all.res'), encoding='utf-8'):
    q = l.strip().split('|')
    if len(q) >= 8:
        old[('67', int(q[0]))] = q

print('status', dict(Counter(r[12] for r in new)))
ok = [r for r in new if r[12] == 'OK']
print('OK', len(ok), 'draws', dict(sorted(Counter(int(r[8]) for r in ok).items())))
print('b3 all zero', sum(1 for r in ok if r[9] == '0'), '/', len(ok))
print('b5 all zero', sum(1 for r in ok if r[10] == '0'), '/', len(ok))
print('b7 dist', dict(Counter(r[11] for r in ok)))
print('max |res|', max(abs(F(r[7])) for r in ok))
print('non-integral rows (|res|>0.01):', sum(1 for r in ok if abs(F(r[7])) > 0.01))
print('m dist OK', dict(sorted(Counter(int(r[6]) for r in ok).items())))

changed = []
for r in ok:
    key = (r[0], int(r[1]))
    q = old.get(key)
    if not q:
        continue
    om = int(q[6]); os_ = F(q[7])
    if om != int(r[6]):
        changed.append((key, om, om * om + os_, int(r[6]), F(r[7]), int(r[8]), r[9]))
print('')
print('m changed', len(changed))
for c in changed:
    print('  %s d=%d  old m=%d (m2=%.6f) -> new m=%d  res=%.1e  draws=%d  h3=%s'
          % (c[0][0], c[0][1], c[1], c[2], c[3], c[4], c[5], c[6]))

print('')
for tag in ('37', '67'):
    sub = [r for r in new if r[0] == tag]
    o = [r for r in sub if r[12] == 'OK']
    print(tag, 'n=%d OK=%d' % (len(sub), len(o)), 'draws>=2:', sum(1 for r in o if int(r[8]) >= 2),
          'b7!=0:', sum(1 for r in o if r[11] != '0'))

# 旧表 67a1 的 m 分布（看 94 号那两个“非 1”是哪些行）
q67 = [(int(k[1]), int(v[6])) for k, v in old.items() if k[0] == '67']
print('')
print('old 67 rows', len(q67), 'm!=1:', [(d, m) for d, m in sorted(q67, key=lambda x: abs(x[0])) if m != 1])
q37 = [(int(k[1]), int(v[6])) for k, v in old.items() if k[0] == '37']
print('old 37 rows', len(q37), 'm!=1 count', sum(1 for d, m in q37 if m != 1),
      'sample', [(d, m) for d, m in sorted(q37, key=lambda x: abs(x[0])) if m != 1][:10])