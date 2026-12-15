# -*- coding: utf-8 -*-
"""97 号：43a1 / 89a1 两条曲线的 rank-2 层补跑（同一流水线，同一证书）"""
import os, subprocess, time
B = r'C:\proj2\_rh14_zeroside'
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from pari_gp import find_gp as _find_gp
GP = _find_gp()
LIB = open(os.path.join(B, '_f3pipelib5.gp'), encoding='utf-8').read()
AI = {'37': '[0,0,1,-1,0]', '67': '[0,1,1,-12,-21]', '43': '[0,1,1,0,0]', '89': '[1,-2,0,0,1]'}
KMAX = 12
W = 8
OUT = os.path.join(B, '_c97g_all.res')
if os.path.exists(OUT):
    os.remove(OUT)

def load(fn):
    with open(os.path.join(B, fn), encoding='utf-8') as f:
        return [int(x) for x in f.read().split() if x.strip()]

tasks = [('37', d) for d in load('_ds37a1.txt')] + [('67', d) for d in load('_ds67_full.txt')] + [('43', d) for d in load('_ds43a1.txt')] + [('89', d) for d in load('_ds89a1.txt')]
print('tasks', len(tasks), flush=True)

def launch(tag, d):
    fn = os.path.join(B, '_c97g_%s_%d.gp' % (tag, abs(d)))
    out = os.path.join(B, '_c97g_%s_%d.out' % (tag, abs(d)))
    err = os.path.join(B, '_c97g_%s_%d.err' % (tag, abs(d)))
    open(fn, 'w', encoding='utf-8').write(
        LIB + "\nrow(\"%s\", %s, %d, %d);\nquit\n" % (tag, AI[tag], d, KMAX))
    fo = open(out, 'w'); fe = open(err, 'w')
    p = subprocess.Popen([GP, '-q', '-s', '1500M', '-f', fn], stdout=fo, stderr=fe, cwd=B)
    return [tag, d, p, fo, fe, out, time.time()]

queue = list(tasks); running = []; done = 0; t0 = time.time()
RETRY = {}
fo_out = open(OUT, 'a', encoding='utf-8')
while queue or running:
    while queue and len(running) < W:
        running.append(launch(*queue.pop(0)))
    time.sleep(0.3)
    for job in running[:]:
        tag, d, p, fo, fe, out, ts = job
        fin = p.poll() is not None
        if not fin and time.time() - ts > 1200:
            p.kill(); p.wait(); fin = True
        if not fin:
            continue
        fo.close(); fe.close()
        txt = open(out, encoding='utf-8', errors='ignore').read()
        lines = [l for l in txt.splitlines() if l.count('|') == 14]
        if lines:
            fo_out.write(lines[-1].strip() + '\n'); fo_out.flush()
            running.remove(job); done += 1
        elif RETRY.get((tag, d), 0) < 2:
            RETRY[(tag, d)] = RETRY.get((tag, d), 0) + 1
            running.remove(job)
            queue.insert(0, (tag, d))
        else:
            fo_out.write('%s|%d|-9|0|0|0|-1|-1|0||||-9|-9|-9|FAIL\n' % (tag, d)); fo_out.flush()
            running.remove(job); done += 1
        if done % 20 == 0:
            print('  %d/%d  %.0fs' % (done, len(tasks), time.time() - t0), flush=True)
fo_out.close()
print('ALL DONE %d rows in %.0f s' % (done, time.time() - t0), flush=True)


