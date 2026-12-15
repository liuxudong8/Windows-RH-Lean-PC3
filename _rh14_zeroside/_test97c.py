# -*- coding: utf-8 -*-
import os, subprocess, time
B = r'C:\proj2\_rh14_zeroside'
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from pari_gp import find_gp as _find_gp
GP = _find_gp()
LIB = open(os.path.join(B, '_f3pipelib3.gp'), encoding='utf-8').read()
AI = {'37': '[0,0,1,-1,0]', '67': '[0,1,1,-12,-21]'}
rows = [('37', -15611), ('37', -20551), ('37', -1711), ('37', -2879), ('37', -29519), ('37', -33695), ('37', -5079)]
for tag, d in rows:
    body = LIB + "\nrow(\"%s\", %s, %d, 12);\nquit\n" % (tag, AI[tag], d)
    fn = os.path.join(B, '_t97c_%s_%d.gp' % (tag, abs(d)))
    open(fn, 'w', encoding='utf-8').write(body)
    t0 = time.time()
    p = subprocess.run([GP, '-q', '-s', '1500M', '-f', fn], capture_output=True, text=True,
                       encoding='utf-8', errors='ignore', cwd=B, timeout=900)
    out = [l for l in (p.stdout or '').splitlines() if l.count('|') == 13]
    print('%-18s %6.1fs  %s' % ('%s d=%d' % (tag, d), time.time() - t0, out[-1] if out else 'NO ROW'))
    if p.stderr and 'error' in p.stderr.lower():
        print('   ERR:', p.stderr.strip()[:300])