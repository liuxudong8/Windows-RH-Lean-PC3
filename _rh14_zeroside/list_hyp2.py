import os, re, pickle
from collections import Counter

ROOT = r'F:\F\BSD_GRH_RH\RH_14\lean\src'
CACHE = r'C:\proj2\_rh14_zeroside\_declidx.pkl'
FNAME = 'EveryCharacterOfLiteratureOfVWin.lean'

idx = pickle.load(open(CACHE, 'rb'))

# 定位该文件
path = None
for short, ds in idx.items():
    for d in ds:
        if d[2].endswith(FNAME):
            path = d[2]
            break
    if path:
        break
print('FILE', path)
txt = open(path, 'r', encoding='utf-8', errors='ignore').read()

# 文件内所有声明
local = []
for short, ds in idx.items():
    for d in ds:
        if d[2] == path:
            local.append((short, d))

# 收集被调用的 LiteratureTheorems.X
called = set(re.findall(r'LiteratureTheorems\.([A-Za-z_][\w\']*)', txt))
called = {c for c in called if c not in ('O',)}
print('CALLED', len(called))

# 对每个被调用名字，找它在文件内的定义，取 := 后的目标
rows = []
for nm in sorted(called):
    d = None
    for short, dd in local:
        if short == nm:
            d = dd
            break
    if d is None:
        continue
    body = txt[d[3]:d[4]]
    m = re.search(r'\)\s*:\s*[^\n]*?:=\s*\n?\s*([A-Za-z_][\w.]*)', body)
    tgt = m.group(1) if m else '(?)'
    rows.append((nm, tgt))

print('ROWS', len(rows))

# 解析目标最终状态
kinds = Counter()
details = []
for nm, tgt in rows:
    short = tgt.split('.')[-1]
    ds = idx.get(short)
    if not ds:
        kinds['MISSING'] += 1
        details.append((nm, tgt, 'MISSING', '', ''))
        continue
    kind, full, p, s, e = ds[0]
    b = ''
    try:
        t2 = open(p, 'r', encoding='utf-8', errors='ignore').read()
        b = t2[s:e][:400]
    except Exception:
        pass
    isprop = bool(re.match(r'\s*def\s+\S+\s*:\s*Prop\b', b))
    tag = kind
    if kind == 'def' and isprop:
        tag = 'def:Prop'
    kinds[tag] += 1
    details.append((nm, tgt, tag, os.path.basename(p), b.split('\n')[0][:90]))

print('--- KIND STATS ---')
for k, v in kinds.items():
    print(k, v)

print('--- DETAIL ---')
for nm, tgt, tag, f, head in details:
    print('%-46s -> %-14s %-46s %s | %s' % (nm, tag, tgt, f, head))
