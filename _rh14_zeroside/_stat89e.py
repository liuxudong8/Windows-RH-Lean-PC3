# -*- coding: utf-8 -*-
"""89 号最终数字：ε2 结构 / 局部符号奇偶 / 五确定性格子 / (3,2) / s 与 Sha 奇偶（修正）"""
import os, glob, re
from collections import Counter, defaultdict
B = r'C:\proj2\_rh14_zeroside'

def tag_of(fn):
    b = os.path.basename(fn)
    if '_c8843' in b: return '43'
    if '_c8889' in b: return '89'
    if re.match(r'_c88_', b): return '37'
    m = re.search(r'_c89[bc]?(\d\d)_', b)
    if m: return m.group(1)
    return None

def rows(pat):
    out = defaultdict(list)
    for fn in glob.glob(os.path.join(B, pat)):
        t = tag_of(fn)
        if not t: continue
        for line in open(fn, encoding='utf-8', errors='ignore'):
            line = line.strip()
            if not line or line.startswith('#'): continue
            q = line.split('|')
            try: out[t].append(q)
            except: pass
    return out

loc = rows('_c89??_*.res')      # d|eps2|type2|c2|nminus|"p:eps:cp,..."
dec = rows('_c88*_all.res')     # d|c|tam|...
sel = rows('_c89b??_*.res')     # d|r|s

def v2n(x):
    x = abs(int(x)); k = 0
    while x and x % 2 == 0: x //= 2; k += 1
    return k

# ---------- 1. ε2 结构：只依赖 (v2(|Δ|), u mod 8)
print('=' * 70); print('1. ε2 局部类')
for t in ('37', '43', '89'):
    tab = defaultdict(set)
    for q in loc[t]:
        d = int(q[0]); e2 = int(q[1]); ty = int(q[2]); c2 = int(q[3])
        tab[(v2n(d), abs(d) % 8)].add((e2, ty, c2))
    print(' curve %s: %d 类' % (t, len(tab)))
    for k in sorted(tab):
        v = tab[k]
        print('   v2=%d u%%8=%d -> %s%s' % (k[0], k[1], sorted(v), '' if len(v) == 1 else '  <<< не单值'))

# ---------- 2. ∏_{p|Δ} ε_p 与 nminus
print('=' * 70); print('2. 局部符号奇偶')
for t in ('37', '43', '89'):
    nm = Counter()
    prod = Counter()
    for q in loc[t]:
        if len(q) < 5: continue
        nm[int(q[4]) % 2] += 1
        pr = 1
        for item in q[5].split(','):
            pp = item.split(':')
            if len(pp) >= 2 and pp[1] in ('1', '-1'):
                pr *= int(pp[1])
        prod[pr] += 1
    print(' curve %s: nminus 奇/偶 = %d/%d ; ∏ε_p = %s' % (t, nm[1], nm[0], dict(prod)))

# ---------- 3. 五确定性格子 + ε2 构成 + s
print('=' * 70); print('3. 格子')
D = {}
for t in dec:
    for q in dec[t]:
        if len(q) < 3: continue
        try: D[(t, int(q[0]))] = (int(q[3]), int(q[2]))
        except: pass
S = {}
for t in sel:
    for q in sel[t]:
        if len(q) < 3: continue
        try: S[(t, int(q[0]))] = int(q[2])
        except: pass

cell = defaultdict(list)
for t in loc:
    for q in loc[t]:
        k = (t, int(q[0]))
        if k not in D: continue
        c, tam = D[k]
        cell[(t, v2n(q[0]), tam)].append((q, c, S.get(k)))

for key in sorted(cell):
    t, v2, tam = key
    lst = cell[key]
    v2s = Counter(v2n(c**2) for _, c, _ in lst)
    n = len(lst)
    # 确定性
    det = (n >= 50 and set(v2s) == {0})
    e2c = Counter(int(q[1]) for q, _, _ in lst)
    sc = Counter(s for _, _, s in lst if s is not None)
    if det or (t == '37' and key[1:] == (2, 2)) or (t == '89' and key[1:] == (2, 2)) or n >= 300:
        print(' %s (v2=%d,tam=%d) n=%4d%s v2(#Sha)=%s ε2=%s s=%s' % (
            t, v2, tam, n, '  [确定性]' if det else '          ',
            dict(sorted(v2s.items())), dict(sorted(e2c.items())), dict(sorted(sc.items()))))

# ---------- 4. (3,2) 细查
print('=' * 70); print('4. (3,2) 格')
for t in ('37', '89'):
    lst = cell.get((t, 3, 2), [])
    if not lst: continue
    e2c = Counter(int(q[1]) for q, _, _ in lst)
    ty = Counter((int(q[2]), int(q[3])) for q, _, _ in lst)
    v2s = Counter(v2n(c**2) for _, c, _ in lst)
    sc = Counter(s for _, _, s in lst if s is not None)
    print(' %s n=%d ε2=%s (type,c2)=%s v2(#Sha)=%s s=%s' % (
        t, len(lst), dict(sorted(e2c.items())), dict(sorted(ty.items())),
        dict(sorted(v2s.items())), dict(sorted(sc.items()))))

# ---------- 5. s 与 Sha 奇偶（正确判据：c 为偶 <=> Sha 偶）
print('=' * 70); print('5. s × Sha 奇偶（修正）')
c5 = Counter()
for (t, d), s in S.items():
    if (t, d) not in D: continue
    c = D[(t, d)][0]
    c5[(s, abs(c) % 2 == 0)] += 1
for s in (0, 2):
    e, o = c5[(s, True)], c5[(s, False)]
    tot = e + o
    if tot: print(' s=%d  n=%d  Sha偶=%d (%.4f)' % (s, tot, e, e / tot))
print()
for t in ('37', '43', '89'):
    cc = Counter()
    for (tt, d), s in S.items():
        if tt != t or (tt, d) not in D: continue
        c = D[(tt, d)][0]
        cc[(s, abs(c) % 2 == 0)] += 1
    for s in (0, 2):
        e, o = cc[(s, True)], cc[(s, False)]
        if e + o: print('   %s s=%d n=%d Sha偶=%.4f' % (t, s, e + o, e / (e + o)))