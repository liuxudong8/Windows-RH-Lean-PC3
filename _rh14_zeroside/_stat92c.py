import os, math
from collections import Counter, defaultdict
B = r'C:\proj2\_rh14_zeroside'

def load(fn, idx):
    out = {}
    fp = os.path.join(B, fn)
    if not os.path.exists(fp): return out
    for l in open(fp, encoding='utf-8'):
        q = l.strip().split('|')
        if len(q) > idx:
            try: out[(q[0], int(q[1]))] = int(float(q[idx]))
            except: pass
    return out

ncv  = load('_c90_all.res', 2)
ords = load('_c91_all.res', 2)

def tag(fn):
    b = os.path.basename(fn)
    return b
import glob
D = {}
for fn in glob.glob(os.path.join(B, '_c88*_all.res')):
    b = os.path.basename(fn)
    t = '43' if '_c8843' in b else ('89' if '_c8889' in b else '37')
    for l in open(fn, encoding='utf-8', errors='ignore'):
        q = l.strip().split('|')
        if len(q) >= 5:
            try: D[(t, int(q[0]))] = int(q[3])
            except: pass

rank2 = set(k for k,v in ords.items() if v == 2)
rank0 = set(D.keys()) - rank2
print('rank2', len(rank2), 'rank0', len(rank0), 'ncv total', len(ncv))
print('rank2 missing ncv:', len([k for k in rank2 if k not in ncv]))

def wilson(k, n):
    if n == 0: return (0,0)
    p = k/n; z = 1.96
    den = 1 + z*z/n
    c = (p + z*z/(2*n))/den
    h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/den
    return (max(0,c-h), min(1,c+h))

def even_ncv(k):
    return ncv.get(k, -1) >= 2

# --- 1. full-coverage density via nCv ---
n2 = len(rank2); e2 = sum(1 for k in rank2 if ncv.get(k,0) >= 2)
n0 = len(rank0); e0 = sum(1 for k in rank0 if ncv.get(k,0) >= 2)
print()
print('=== 1. nCv 全量密度 ===')
print('rank2: Sha[2] != 0  %4d / %4d = %.4f%%  95%%CI [%.4f%%, %.4f%%]' % (e2,n2,100*e2/n2,*[100*x for x in wilson(e2,n2)]))
print('rank0: Sha 偶         %4d / %4d = %.4f%%  95%%CI [%.4f%%, %.4f%%]' % (e0,n0,100*e0/n0,*[100*x for x in wilson(e0,n0)]))
print('ratio = %.1f x' % ((e0/n0)/(e2/n2)))
print('rank2 nCv dist:', dict(Counter(ncv.get(k,-1) for k in rank2)))
print('rank0 nCv dist:', dict(Counter(ncv.get(k,-1) for k in rank0)))

# --- 2. 抽样偏 check: decoded vs undecoded within rank2 ---
dec = {}
for l in open(os.path.join(B,'_c92_all.res'), encoding='utf-8'):
    q = l.strip().split('|')
    if len(q) == 8:
        dec[(q[0], int(q[1]))] = int(q[4])
solved = set(k for k,v in dec.items() if v == 2)
print()
print('=== 2. 786 可解子样本是否偏向小 |d| ===')
print('solved', len(solved))
e_s = sum(1 for k in solved if ncv.get(k,0) >= 2)
rest = rank2 - solved
e_r = sum(1 for k in rank2 - solved if ncv.get(k,0) >= 2)
print('solved   Sha[2]!=0: %d/%d' % (e_s, len(solved)))
print('unsolved Sha[2]!=0: %d/%d' % (e_r, len(rest)))
import statistics
print('median |d| solved=%d unsolved=%d' % (statistics.median(abs(k[1]) for k in solved),
                                            statistics.median(abs(k[1]) for k in rest)))

# --- 3. |d| 分层密度（共同支撑）---
print()
print('=== 3. 按 |d| 十分位分层 ===')
def decile_map(keys):
    ds = sorted(abs(k[1]) for k in keys)
    cuts = [ds[int(len(ds)*i/10)] for i in range(1,10)]
    m = {}
    for k in keys:
        a = abs(k[1]); b = 0
        for c in cuts:
            if a > c: b += 1
        m[k] = b
    return m, cuts
m0, c0 = decile_map(rank0)
m2, c2 = decile_map(rank2)
print('%-4s %-18s %-10s %-18s %-10s' % ('bin','rank0 区间','Sha偶率','rank2 区间','Sha[2]率'))
for b in range(10):
    k0 = [k for k in rank0 if m0[k]==b]; k2 = [k for k in rank2 if m2[k]==b]
    a0 = '%d-%d' % (min(abs(k[1]) for k in k0), max(abs(k[1]) for k in k0)) if k0 else '-'
    a2 = '%d-%d' % (min(abs(k[1]) for k in k2), max(abs(k[1]) for k in k2)) if k2 else '-'
    r0 = 100*sum(1 for k in k0 if ncv.get(k,0)>=2)/len(k0) if k0 else 0
    r2 = 100*sum(1 for k in k2 if ncv.get(k,0)>=2)/len(k2) if k2 else 0
    print('%-4d %-18s %6.2f%% (%4d) %-18s %6.2f%% (%3d)' % (b, a0, r0, len(k0), a2, r2, len(k2)))

# --- 4. 结构性必要条件 ---
print()
print('=== 4. 必要条件 nCv >= 2 在 rank2 层的命中率 ===')
print('rank2 nCv>=2: %d/%d' % (e2, n2))
print('若 nCv 与秩无关，P(933 行全 >=2) = (%.3f)^933 = %.3e' % (e0/n0 + (2107-2107)/n0, (e0/n0)**933))
