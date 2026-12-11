# -*- coding: utf-8 -*-
"""按 v2(Δ) 切三条曲线：看 P(Sha 奇) 是否只由 2-进分歧深度决定"""
import glob, math
from collections import Counter, defaultdict
B = r'C:\proj2\_rh14_zeroside'


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def dop(n):
    k = 0
    while n % 2 == 0:
        n //= 2
    p = 3
    while p * p <= n:
        if n % p == 0:
            k += 1
            while n % p == 0:
                n //= p
        p += 2
    if n > 1:
        k += 1
    return k


def tsf(n):
    return dop(n) + (1 if n % 2 == 0 else 0)


def chi2_sf(x, df=1):
    return math.erfc(math.sqrt(x / 2)) if df == 1 else math.exp(-x / 2)


# 37a1
R37 = []
for fn in glob.glob(B + r'\_c87_*.res'):
    for ln in open(fn, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) != 5 or f[1] == '0':
            continue
        a, b = f[4].split(',')
        d = int(f[0])
        R37.append(dict(cur='37a1', d=d, N=-d, tam=int(f[2]), sha=int(f[3]) ** 2,
                        t=tsf(-d), v=v2(-d)))

# 43a1
c43 = {}
for i in (1, 2, 3, 4):
    for ln in open(B + r'\_c86_%d.res' % i, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) == 4 and f[0].startswith('-') and f[1].isdigit():
            c43.setdefault(int(f[0]), int(f[1]))
t43 = {}
for ln in open(B + r'\_tam86.res', encoding='utf-8', errors='ignore'):
    f = ln.strip().split('|')
    if len(f) >= 2 and f[0].startswith('-') and f[1].isdigit():
        t43[int(f[0])] = int(f[1])
R43 = []
for d, c in c43.items():
    if c == 0 or d not in t43:
        continue
    tam = t43[d]
    k = v2(tam)
    # 86 号口径：c²·2^(k mod 2)/tam = Sha
    sha = c * c * (2 if k % 2 == 1 else 1) // tam
    R43.append(dict(cur='43a1', d=d, N=-d, tam=tam, sha=sha, t=tsf(-d), v=v2(-d)))

# 89a1
c89 = {}
for fn in ('_c81b.res', '_c84w_clean.res'):
    for ln in open(B + '\\' + fn, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) == 4 and f[0].startswith('-'):
            c89.setdefault(int(f[0]), int(f[1]))
t89 = {}
for fn in ('_tam81.res', '_c84w_tam.res'):
    for ln in open(B + '\\' + fn, encoding='utf-8', errors='ignore'):
        f = ln.strip().split('|')
        if len(f) >= 2 and f[0].startswith('-') and f[1].isdigit():
            t89[int(f[0])] = int(f[1])
R89 = []
for d, c in c89.items():
    if c == 0 or d not in t89:
        continue
    tam = t89[d]
    k = v2(tam)
    sha = c * c * (2 if k % 2 == 1 else 1) // tam
    R89.append(dict(cur='89a1', d=d, N=-d, tam=tam, sha=sha, t=tsf(-d), v=v2(-d)))

for lab, R in (('37a1', R37), ('43a1', R43), ('89a1', R89)):
    print('\n===== %s  n=%d =====' % (lab, len(R)))
    print(' 按 v2(Δ):')
    for v in sorted(set(r['v'] for r in R)):
        s = [r for r in R if r['v'] == v]
        p = sum(1 for r in s if r['sha'] % 2) / len(s)
        print('   v2(Δ)=%d  n=%4d  P(Sha奇)=%.3f   t 分布=%s' %
              (v, len(s), p, dict(sorted(Counter(r['t'] for r in s).items()))))
    print(' 按 v2(Δ) × t:')
    for v in sorted(set(r['v'] for r in R)):
        line = '   v2=%d ' % v
        for t in (1, 2, 3, 4):
            s = [r for r in R if r['v'] == v and r['t'] == t]
            line += '| t=%d %s ' % (t, ('%.3f(%d)' % (sum(1 for r in s if r['sha'] % 2) / len(s), len(s))) if len(s) >= 8 else '—')
        print(line)

print('\n=== 合并三曲线按 v2(Δ) ===')
ALL = R37 + R43 + R89
for v in sorted(set(r['v'] for r in ALL)):
    s = [r for r in ALL if r['v'] == v]
    p = sum(1 for r in s if r['sha'] % 2) / len(s)
    print('  v2=%d  n=%4d  P=%.3f' % (v, len(s), p))

print('\n=== v2(Δ)=0 层内按 t（三曲线合并）===')
for t in (1, 2, 3, 4):
    s = [r for r in ALL if r['v'] == 0 and r['t'] == t]
    if s:
        print('  t=%d n=%4d P=%.3f' % (t, len(s), sum(1 for r in s if r['sha'] % 2) / len(s)))