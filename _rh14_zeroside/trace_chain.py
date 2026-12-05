import os, re, sys, pickle
from collections import defaultdict, deque, Counter

ROOT = r'F:\F\BSD_GRH_RH\RH_14\lean\src'
CACHE = r'C:\proj2\_rh14_zeroside\_declidx.pkl'

DECL = re.compile(
    r"^(?:@\[[^\]]*\]\s*)?"
    r"(?:noncomputable\s+|private\s+|protected\s+|partial\s+|unsafe\s+|scoped\s+|local\s+)*"
    r"(theorem|lemma|def|abbrev|structure|class|inductive|instance)\s+"
    r"([A-Za-z\u00a1-\uffff][\w.'\u00a1-\uffff]*)", re.M)

KEYWORDS = {
    'theorem','lemma','def','abbrev','structure','class','inductive','instance',
    'by','at','fun','let','have','show','exact','apply','intro','cases','rcases',
    'simp','rw','calc','this','if','then','else','match','with','do','where','from',
    'Type','Prop','Sort','variable','open','namespace','end','section','noncomputable',
    'private','protected','partial','unsafe','scoped','local','attribute','import','using',
    'obtain','refine','constructor','split','ext','congr','ring','linarith','norm_num',
    'positivity','omega','decide','rfl','trivial','subst','induction','generalize',
    'simp_all','field_simp','push_cast','norm_cast','exact_mod_cast','assumption',
    'specialize','exists','existsi','use','choose','classical','set','clear','rename_i',
    'next','example','motive','termination_by','decreasing_by','notation','macro','syntax',
}

idx = pickle.load(open(CACHE, 'rb'))
print('INDEX names=%d decls=%d' % (len(idx), sum(len(v) for v in idx.values())), flush=True)

TARGET = 'riemannHypothesis'
MAXN = 30000
MAXDEPTH = 8
MAXKIDS = 14

fcache = {}
def get_body(path, s, e):
    if path not in fcache:
        try:
            fcache[path] = open(path, 'r', encoding='utf-8', errors='ignore').read()
        except Exception:
            fcache[path] = ''
    return fcache[path][s:e]

def lineno(path, off):
    t = fcache.get(path, '')
    return t.count('\n', 0, off) + 1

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
missing = []
order = [TARGET]
q = deque([TARGET])

while q and len(seen) < MAXN:
    name = q.popleft()
    d = pick(name)
    if d is None:
        kind_of[name] = 'EXTERNAL'
        loc_of[name] = ''
        missing.append(name)
        continue
    kind, full, path, s, e = d
    kind_of[name] = kind
    body = get_body(path, s, e)
    loc_of[name] = '%s:%d' % (os.path.basename(path), lineno(path, s))
    if depth_of[name] >= MAXDEPTH:
        continue
    toks = set(re.findall(r"[A-Za-z_][\w']*", body))
    kids = [tk for tk in toks if tk not in KEYWORDS and tk not in seen and tk in idx]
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
print('EXTERNAL', len(missing))

print('--- TREE depth<=4 ---')
def show(n, ind):
    if n not in kind_of:
        return
    print('%s%s [%s] %s' % ('..' * ind, n, kind_of.get(n, '?'), loc_of.get(n, '')))
    if depth_of.get(n, 99) >= 4:
        return
    ch = [k for k in order if parent.get(k) == n]
    ch.sort(key=lambda x: depth_of.get(x, 99))
    for c in ch[:8]:
        show(c, ind + 1)
show(TARGET, 0)

print('--- LEAVES at depth==MAXDEPTH ---')
leaves = [k for k in order if depth_of.get(k) == MAXDEPTH]
for k in leaves[:30]:
    print(k, kind_of.get(k), loc_of.get(k))

print('--- EXTERNAL top ---')
for m in missing[:30]:
    print(m)
