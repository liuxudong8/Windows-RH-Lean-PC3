# -*- coding: utf-8 -*-
import os, io
from collections import Counter
B = r'C:\proj2\_rh14_zeroside'

def F(s):
    try:
        return float(s.replace(' ', '').replace('E', 'e'))
    except Exception:
        return 0.0

raw = [l.strip().split('|') for l in io.open(os.path.join(B, '_c97d_all.res'), encoding='utf-8') if l.strip()]
R = {}
bad_len = 0
for r in raw:
    if len(r) == 12:
        r = r[:11] + ['-9', '-9'] + r[11:]
        bad_len += 1
    R[(r[0], int(r[1]))] = r
if bad_len:
    print('rows padded from FAIL line:', bad_len)
new = list(R.values())
print('raw %d  unique %d' % (len(raw), len(new)))

old = {}
for l in io.open(os.path.join(B, '_c92_all.res'), encoding='utf-8'):
    q = l.strip().split('|')
    if len(q) >= 8:
        old[(q[0], int(q[1]))] = q
for l in io.open(os.path.join(B, '_c94_all.res'), encoding='utf-8'):
    q = l.strip().split('|')
    if len(q) >= 8:
        old[('67', int(q[0]))] = q

print('old %d' % len(old))
print('status', dict(Counter(r[13] for r in new)))
ok = [r for r in new if r[13] == 'OK']
skip = [r for r in new if r[13] != 'OK']
print('OK %d  SKIP/REJ %d' % (len(ok), len(skip)))
print('m dist', dict(sorted(Counter(int(r[6]) for r in ok).items())))
print('draws dist', dict(sorted(Counter(int(r[8]) for r in ok).items())))
print('b2 nonzero in accepted draw', sum(1 for r in ok if r[11] not in ('0',)), '/', len(ok))
print('b7 dist', dict(Counter(r[12] for r in ok)))
print('max |res|', max(abs(F(r[7])) for r in ok))

# 历史上出现过非零 bad 的行（= 被拒的抽基）
poison = [r for r in ok if any(x not in ('0', '') for x in r[9].split(';')) or any(x not in ('0', '') for x in r[10].split(';'))]
print('')
print('rows that hit a poisoned draw at least once:', len(poison))
for r in sorted(poison, key=lambda x: (x[0], abs(int(x[1])))):
    print('  %s d=%-8s m=%s draws=%s h3=%s h5=%s b2=%s' % (r[0], r[1], r[6], r[8], r[9], r[10], r[11]))

changed = []
for r in ok:
    key = (r[0], int(r[1]))
    q = old.get(key)
    if not q:
        continue
    om = int(q[6]); os_ = F(q[7])
    if om != int(r[6]):
        changed.append((key, om, om * om + os_, int(r[6]), F(r[7]), int(r[8]), r[9], r[11]))
print('')
print('m changed:', len(changed))
for c in sorted(changed, key=lambda x: (x[0][0], abs(x[0][1]))):
    print('  %s d=%-8d old m=%d (m2=%.6f) -> new m=%d res=%.1e draws=%d h3=%s b2=%s'
          % (c[0][0], c[0][1], c[1], c[2], c[3], c[4], c[5], c[6], c[7]))

# 覆盖：新表 OK 但旧表 m<0；旧表 m>=0 但新表 SKIP
gained = [r for r in ok if (r[0], int(r[1])) in old and int(old[(r[0], int(r[1]))][6]) < 0]
lost = [r for r in skip if (r[0], int(r[1])) in old and int(old[(r[0], int(r[1]))][6]) >= 0]
print('')
print('newly decoded (old m<0):', len(gained), ' | old had value but now SKIP:', len(lost))
print('  lost sample:', [(r[0], r[1]) for r in lost][:20])

print('')
for tag in ('37', '67'):
    sub = [r for r in new if r[0] == tag]
    o = [r for r in sub if r[13] == 'OK']
    print(tag, 'n=%d OK=%d' % (len(sub), len(o)), 'm=1:', sum(1 for r in o if int(r[6]) == 1),
          'm>1:', sum(1 for r in o if int(r[6]) > 1), 'draws>=2:', sum(1 for r in o if int(r[8]) > 1))

print('')
print('37a1/67a1 rank-2 layer, Sha=1 share of decodable:')
for tag in ('37', '67'):
    o = [r for r in new if r[0] == tag and r[13] == 'OK']
    print('  %s: %d/%d = %.2f%%' % (tag, sum(1 for r in o if int(r[6]) == 1), len(o),
                                    100.0 * sum(1 for r in o if int(r[6]) == 1) / max(1, len(o))))
o = [r for r in new if r[13] == 'OK']
print('  all: %d/%d = %.2f%%' % (sum(1 for r in o if int(r[6]) == 1), len(o),
                                  100.0 * sum(1 for r in o if int(r[6]) == 1) / max(1, len(o))))
print('')
print('non-1 rows:', [(r[0], r[1], 'm=%s' % r[6], 'sha=%.4f' % (int(r[6]) ** 2 + F(r[7]))) for r in o if int(r[6]) != 1])
