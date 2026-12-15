# -*- coding: utf-8 -*-
"""单点验证：同一条曲线 d=-22395，逐一抽取 ellrank 基，打印 bad3 与 sha。
   若证书测的是真东西，未饱和基的 sha 应恰为饱和基的 1/9。"""
import os, subprocess
B = r'C:\proj2\_rh14_zeroside'
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from pari_gp import find_gp as _find_gp
GP = _find_gp()
LIB = open(os.path.join(B, '_f3pipelib.gp'), encoding='utf-8').read()

CODE = LIB + """
show(ai0, d, K) =
{
  my(E0, Lc, T, ai, NE, Om, tam, to, L2, k, R, P1, P2, b3, Reg, sha);
  E0 = ellinit(ai0);
  Lc = lfuncreate(E0);
  T = ellminimalmodel(ellinit(elltwist(E0, d)));
  ai = [T[1], T[2], T[3], T[4], T[5]];
  NE = ellglobalred(T)[1];
  Om = T.omega[1] * if(T.disc > 0, 2, 1);
  tam = ellglobalred(T)[3];
  to = #elltors(T)[1];
  L2 = lfun(lfuntwist(Lc, d), 1.0, 2);
  for(k = 1, K,
    R = ellrank(T, 2);
    if(R[1] == 2 && #R[4] == 2,
      P1 = R[4][1]; P2 = R[4][2];
      b3 = cerbad(T, ai, d, NE, P1, P2, 3);
      Reg = matdet(ellheightmatrix(T, [P1, P2]));
      sha = L2 * to * to / (2 * Om * Reg * tam);
      print(k, "|bad3=", b3, "|Reg=", Reg, "|sha=", sha)
    ,
      print(k, "| nodraw")
    )
  );
}
show([0,1,1,-12,-21], -22395, 6);
quit
"""
fn = os.path.join(B, '_t97ratio.gp')
open(fn, 'w', encoding='utf-8').write(CODE)
p = subprocess.run([GP, '-q', '-s', '1500M', '-f', fn], capture_output=True, text=True,
                   encoding='utf-8', errors='ignore', cwd=B, timeout=900)
print(p.stdout)
print(p.stderr[:500] if p.stderr else '')