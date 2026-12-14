# -*- coding: utf-8 -*-
import os, io
from collections import Counter
B = r'C:\proj2\_rh14_zeroside'

def F(s):
    try:
        return float(s.replace(' ', '').replace('E', 'e'))
    except Exception:
        return 0.0

raw = [l.strip().split('|') for l in io.open(os.path.join(B, '_c97h_all.res'), encoding='utf-8') if l.strip()]
R = {}
pad = 0
for r in raw:
    if len(r) == 13:
        r = r[:11] + ['-9', '-9'] + r[11:]
        pad += 1
    R[(r[0], int(r[1]))] = r
print('raw %d  unique %d  padded %d' % (len(raw), len(R), pad))

old = {}
for l in io.open(os.path.join(B, '_c92_all.res'), encoding='utf-8'):
    q = l.strip().split('|')
    if len(q) >= 8:
        old[(q[0], int(q[1]))] = q
for l in io.open(os.path.join(B, '_c94_all.res'), encoding='utf-8'):
    q = l.strip().split('|')
    if len(q) >= 8:
        old[('67', int(q[0]))] = q

new = list(R.values())
print('old %d' % len(old))
st = Counter(r[14] for r in new)
print('status', dict(st))
ok = [r for r in new if r[14] == 'OK']
print('OK %d' % len(ok))
print('m dist', dict(sorted(Counter(int(r[6]) for r in ok).items())))
print('draws', dict(sorted(Counter(int(r[8]) for r in ok).items())))
print('d2 (=dim Sha[2]) dist', dict(Counter(r[13] for r in ok)))
print('max |res|', max(abs(F(r[7])) for r in ok))
print('non-integral rows', sum(1 for r in ok if abs(F(r[7])) > 0.01))

# 奇偶校验：d2 == 0  <=>  m^2 奇
bad_par = [(r[0], r[1], r[6], r[13]) for r in ok if (r[13] == '0') != (int(r[6]) % 2 == 1)]
print('parity violations:', len(bad_par), bad_par[:10])

poison = [r for r in ok if any(x not in ('0', '') for x in r[9].split(';'))
          or any(x not in ('0', '') for x in r[10].split(';'))]
print('')
print('rows hitting a rejected (poisoned) draw:', len(poison))
for r in sorted(poison, key=lambda x: (x[0], abs(int(x[1])))):
    print('  %s d=%-8s m=%s draws=%s h3=%s h5=%s b2=%s d2=%s' % (r[0], r[1], r[6], r[8], r[9], r[10], r[11], r[13]))

changed = []
for r in ok:
    key = (r[0], int(r[1]))
    q = old.get(key)
    if not q:
        continue
    om = int(q[6])
    if om != int(r[6]):
        changed.append((key, om, om * om + F(q[7]), int(r[6]), F(r[7]), int(r[8]), r[9], r[11]))
print('')
print('m changed:', len(changed))
for c in sorted(changed, key=lambda x: (x[0][0], abs(x[0][1]))):
    print('  %s d=%-8d old m=%d (m2=%.6f) -> new m=%d res=%.1e draws=%d h3=%s b2=%s'
          % (c[0][0], c[0][1], c[1], c[2], c[3], c[4], c[5], c[6], c[7]))

rej = [r for r in new if r[14] == 'REJ']
print('')
print('REJ rows (%d):' % len(rej))
for r in sorted(rej, key=lambda x: (x[0], abs(int(x[1])))):
    print('  %s d=%-8s draws=%s h3=%s b2=%s' % (r[0], r[1], r[8], r[9], r[11]))

print('')
for tag in ('37', '67', '43', '89'):
    sub = [r for r in new if r[0] == tag]
    o = [r for r in sub if r[14] == 'OK']
    print(tag, 'n=%d OK=%d' % (len(sub), len(o)), 'm=1:', sum(1 for r in o if int(r[6]) == 1),
          'm>1:', sum(1 for r in o if int(r[6]) > 1), 'draws>=2:', sum(1 for r in o if int(r[8]) > 1))
print('')
print('non-1 rows:', [(r[0], r[1], 'm=%s' % r[6], 'sha=%.4f' % (int(r[6]) ** 2 + F(r[7])), 'd2=' + r[13]) for r in ok if int(r[6]) != 1])
print('')
o = [r for r in new if r[14] == 'OK']
print('all: Sha=1 %d/%d = %.2f%%' % (sum(1 for r in o if int(r[6]) == 1), len(o),
                                     100.0 * sum(1 for r in o if int(r[6]) == 1) / len(o)))
