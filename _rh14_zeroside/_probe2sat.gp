default(parisize,1200000000);
default(parisizemax,2000000000);

\\ ℓ=2 证书的单元检验：拿一个已知指数 2 的子格 (P1, 2P2)，证它必须被拒
unit2(ai0, d) =
{
  my(E0, T, ai, NE, R, P1, P2, b2sat, b2bad, Reg1, Reg2, sha1, sha2);
  E0 = ellinit(ai0);
  T = ellminimalmodel(ellinit(elltwist(E0, d)));
  ai = [T[1], T[2], T[3], T[4], T[5]];
  NE = ellglobalred(T)[1];
  R = ellrank(T, 2);
  print("ellrank full = ", R[1], " ", R[2], " npts ", #R[4]);
  P1 = R[4][1]; P2 = R[4][2];
  b2sat = cerbad(T, ai, d, NE, P1, P2, 2, 800);
  b2bad = cerbad(T, ai, d, NE, P1, ellmul(T, P2, 2), 2, 800);
  Reg1 = matdet(ellheightmatrix(T, [P1, P2]));
  Reg2 = matdet(ellheightmatrix(T, [P1, ellmul(T, P2, 2)]));
  sha1 = lfun(lfuntwist(lfuncreate(E0), d), 1.0, 2) / (2 * T.omega[1] * if(T.disc > 0, 2, 1) * Reg1 * ellglobalred(T)[3]);
  sha2 = lfun(lfuntwist(lfuncreate(E0), d), 1.0, 2) / (2 * T.omega[1] * if(T.disc > 0, 2, 1) * Reg2 * ellglobalred(T)[3]);
  print("saturated basis:  bad2 = ", b2sat, "   Reg = ", Reg1, "   sha = ", sha1);
  print("index-2 sublattice: bad2 = ", b2bad, "   Reg = ", Reg2, "   sha = ", sha2);
  print("Reg ratio = ", Reg2 / Reg1, "   (expected 4)");
  print("tam = ", ellglobalred(T)[3], "  disc = ", T.disc, "  tors = ", #elltors(T)[1]);
}

p() =
{
  print("=== 37a1, d = -15611");
  unit2([0,0,1,-1,0], -15611);
  print("");
  print("=== 37a1, d = -20551");
  unit2([0,0,1,-1,0], -20551);
  print("");
  print("=== 67a1, d = -22395");
  unit2([0,1,1,-12,-21], -22395);
}

p();
quit