# -*- coding: utf-8 -*-
"""97 号附加：只取 ellrank 的第三个分量（2-部缺陷 dim Sha[2]），用来做奇偶校验，不算 L 值"""
import os, subprocess, time
B = r'C:\proj2\_rh14_zeroside'
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from pari_gp import find_gp as _find_gp
GP = _find_gp()
AI = {'37': '[0,0,1,-1,0]', '43': '[0,1,1,0,0]', '89': '[1,-2,0,0,1]', '67': '[0,1,1,-12,-21]'}
CODE = """default(parisize,600000000);
one(ai0, d) =
{
  my(E0, T, R);
  E0 = ellinit(ai0);
  T = ellminimalmodel(ellinit(elltwist(E0, d)));
  R = ellrank(T, 2);
  print(d, "|", R[1], "|", R[2], "|", if(#R >= 3, R[3], -9), "|", #R[4]);
}
one(%s, %d);
quit
"""
W = 10
OUT = os.path.join(B, '_c97f_d2.res')
if os.path.exists(OUT):
    os.remove(OUT)

def load(fn):
    with open(os.path.join(B, fn), encoding='utf-8') as f:
        return [int(x) for x in f.read().split() if x.strip()]

tasks = ([('37', d) for d in load('_ds37a1.txt')] + [('67', d) for d in load('_ds67_full.txt')]
         + [('43', d) for d in load('_ds43a1.txt')] + [('89', d) for d in load('_ds89a1.txt')])
print('tasks', len(tasks), flush=True)

def launch(tag, d):
    fn = os.path.join(B, '_c97f_%s_%d.gp' % (tag, abs(d)))
    out = os.path.join(B, '_c97f_%s_%d.out' % (tag, abs(d)))
    open(fn, 'w', encoding='utf-8').write(CODE % (AI[tag], d))
    fo = open(out, 'w')
    p = subprocess.Popen([GP, '-q', '-s', '1500M', '-f', fn], stdout=fo, stderr=subprocess.DEVNULL, cwd=B)
    return [tag, d, p, fo, out, time.time()]

queue = list(tasks); running = []; done = 0; t0 = time.time()
fo_out = open(OUT, 'a', encoding='utf-8')
while queue or running:
    while queue and len(running) < W:
        running.append(launch(*queue.pop(0)))
    time.sleep(0.25)
    for job in running[:]:
        tag, d, p, fo, out, ts = job
        fin = p.poll() is not None
        if not fin and time.time() - ts > 600:
            p.kill(); p.wait(); fin = True
        if not fin:
            continue
        fo.close()
        txt = open(out, encoding='utf-8', errors='ignore').read()
        lines = [l for l in txt.splitlines() if l.count('|') == 4]
        if lines:
            fo_out.write('%s|%s\n' % (tag, lines[-1].strip())); fo_out.flush()
        else:
            fo_out.write('%s|%d|-9|-9|-9|0\n' % (tag, d)); fo_out.flush()
        running.remove(job); done += 1
        if done % 50 == 0:
            print('  %d/%d  %.0fs' % (done, len(tasks), time.time() - t0), flush=True)
fo_out.close()
print('ALL DONE %d in %.0f s' % (done, time.time() - t0), flush=True)