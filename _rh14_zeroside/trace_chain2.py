import os, re, pickle
from collections import deque, Counter, defaultdict

ROOT = r'F:\F\BSD_GRH_RH\RH_14\lean\src'
CACHE = r'C:\proj2\_rh14_zeroside\_declidx.pkl'

idx = pickle.load(open(CACHE, 'rb'))
print('INDEX names=%d decls=%d' % (len(idx), sum(len(v) for v in idx.values())), flush=True)

TARGET = 'riemannHypothesis'
MAXN = 4000
MAXDEPTH = 14
MAXKIDS = 8

fcache = {}
def get_body(path, s, e):
    if path not in fcache:
        try:
            fcache[path] = open(path, 'r', encoding='utf-8', errors='ignore').read()
        except Exception:
            fcache[path] = ''
    return fcache[path][s:e]

def lineno(path, off):
    return fcache.get(path, '').count('\n', 0, off) + 1

def pick(name):
    defs = idx.get(name)
    if not defs:
        return None
    if name == TARGET:
        for d in defs:
            if d[2].endswith('Main.lean'):
                return d
    for d in defs:
        if not os.path.basename(d[2]).startswith('_'):
            return d
    return defs[0]

seen = {TARGET}
parent = {TARGET: None}
depth_of = {TARGET: 0}
kind_of = {}
loc_of = {}
external = []
order = [TARGET]
q = deque([TARGET])

while q and len(seen) < MAXN:
    name = q.popleft()
    d = pick(name)
    if d is None:
        kind_of[name] = 'EXTERNAL'
        loc_of[name] = ''
        external.append(name)
        continue
    kind, full, path, s, e = d
    kind_of[name] = kind
    body = get_body(path, s, e)
    loc_of[name] = '%s:%d' % (os.path.basename(path), lineno(path, s))
    if depth_of[name] >= MAXDEPTH:
        continue
    toks = set(re.findall(r"[A-Za-z_][\w']*", body))
    kids = []
    for tk in toks:
        if len(tk) < 5:
            continue
        ds = idx.get(tk)
        if not ds or len(ds) > 3:
            continue
        if tk in seen:
            continue
        kids.append(tk)
    kids.sort(key=lambda x: -len(x))
    for k in kids[:MAXKIDS]:
        if k in seen:
            continue
        seen.add(k)
        parent[k] = name
        depth_of[k] = depth_of[name] + 1
        q.append(k)
        order.append(k)

print('REACHABLE %d' % len(seen))
print('KINDS', dict(Counter(kind_of[k] for k in order if k in kind_of)))
print('DEPTH_HIST', dict(sorted(Counter(depth_of[k] for k in order if k in depth_of).items())))
print('EXTERNAL', len(external))

print('--- TREE depth<=9 ---')
def show(n, ind):
    if n not in kind_of:
        return
    print('%s%s [%s] %s' % ('..' * ind, n, kind_of.get(n, '?'), loc_of.get(n, '')))
    if depth_of.get(n, 99) >= 9:
        return
    ch = [k for k in order if parent.get(k) == n]
    ch.sort(key=lambda x: depth_of.get(x, 99))
    for c in ch[:6]:
        show(c, ind + 1)
show(TARGET, 0)

print('--- deepest nodes (theorem only) ---')
th = [k for k in order if kind_of.get(k) == 'theorem']
th.sort(key=lambda x: -depth_of.get(x, 0))
for k in th[:25]:
    print('d=%d %s %s' % (depth_of[k], k, loc_of.get(k, '')))
