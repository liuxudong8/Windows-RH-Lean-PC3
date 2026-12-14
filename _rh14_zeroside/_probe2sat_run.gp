\\ 97 号 v3：解码流水线内嵌 ℓ-饱和证书（ℓ = 2, 3, 5 为门槛；7 记录并兼门槛）
\\ step: 1 = 找到证书（S ∉ ℓE(F_p)）；-1 = 有可用素数但每个都给 O；0 = 该素数不可用

step(E, ai, S, d, NE, p, ell) =
{
  my(N, g, A, W);
  if(d % p == 0, return(0));
  if(NE % p == 0, return(0));
  N = iferr(ellcard(E, p), E, 0);
  if(N == 0, return(0));
  if(N % ell != 0, return(0));
  g = iferr(ellgroup(E, p), E, [0]);
  if(#g[1] > 1, return(0));
  A = ellinit(ai, p);
  W = iferr(ellmul(A, S, N/ell), E, 0);
  if(type(W) == "t_INT", return(0));
  if(#W > 1, return(1));
  return(-1);
}

certify(E, ai, S, d, NE, ell, PMAX) =
{
  my(pl, j, s, seen);
  pl = primes(PMAX); seen = 0;
  for(j = 1, #pl,
    s = step(E, ai, S, d, NE, pl[j], ell);
    if(s == 1, return(1));
    if(s == -1, seen = 1)
  );
  if(seen == 1, return(0));
  return(-1);
}

cerbad(E, ai, d, NE, P1, P2, ell, PMAX) =
{
  my(a, b, S, bad, c, unk);
  bad = 0; unk = 0;
  for(a = 0, ell - 1,
    for(b = 0, ell - 1,
      if(a + b == 0, next);
      S = elladd(E, ellmul(E, P1, a), ellmul(E, P2, b));
      c = certify(E, ai, S, d, NE, ell, PMAX);
      if(c == 0, bad = bad + 1);
      if(c == -1, unk = unk + 1)
    )
  );
  if(unk > 0, if(bad == 0, return(-1)));
  return(bad);
}

row(tag, ai0, d, KMAX) =
{
  my(E0, Lc, T, ai, NE, Om, tam, to, L2, k, R, P1, P2, b2, b3, b5, b7, h3, h5, Reg, sha, m, res, acc, ok);
  E0 = ellinit(ai0);
  Lc = lfuncreate(E0);
  T = ellminimalmodel(ellinit(elltwist(E0, d)));
  ai = [T[1], T[2], T[3], T[4], T[5]];
  NE = ellglobalred(T)[1];
  Om = T.omega[1] * if(T.disc > 0, 2, 1);
  tam = ellglobalred(T)[3];
  to = #elltors(T)[1];
  L2 = lfun(lfuntwist(Lc, d), 1.0, 2);
  acc = 0; k = 0; h3 = ""; h5 = ""; ok = 0; R = [0, 0]; b2 = -9; b7 = -9;
  while(k < KMAX && acc == 0,
    k = k + 1;
    R = ellrank(T, 2);
    ok = 0;
    if(R[1] == 2, if(#R[4] == 2, ok = 1));
    if(ok == 1, b2 = cerbad(T, ai, d, NE, R[4][1], R[4][2], 2, 800));
    if(ok == 1, b3 = cerbad(T, ai, d, NE, R[4][1], R[4][2], 3, 800));
    if(ok == 1, b5 = cerbad(T, ai, d, NE, R[4][1], R[4][2], 5, 800));
    if(ok == 1, h3 = Str(h3, if(k > 1, ";", ""), b3));
    if(ok == 1, h5 = Str(h5, if(k > 1, ";", ""), b5));
    if(ok == 1, if(b2 <= 0, if(b3 == 0, if(b5 == 0, b7 = cerbad(T, ai, d, NE, R[4][1], R[4][2], 7, 2000)))));
    if(ok == 1, if(b2 <= 0, if(b3 == 0, if(b5 == 0, if(b7 <= 0, acc = -1)))));
    if(acc == -1,
      P1 = R[4][1]; P2 = R[4][2];
      Reg = matdet(ellheightmatrix(T, [P1, P2]));
      if(Reg <= 0, acc = 0);
      if(Reg > 0, sha = L2 * to * to / (2 * Om * Reg * tam));
      if(Reg > 0, m = round(sqrt(sha)));
      if(Reg > 0, res = sha - m * m);
      if(Reg > 0, acc = 1)
    )
  );
  if(acc == 1, print(tag, "|", d, "|", R[1], "|", #R[4], "|", tam, "|", to, "|", m, "|", res, "|", k, "|", h3, "|", h5, "|", b2, "|", b7, "|OK"));
  if(acc == 0, print(tag, "|", d, "|-9|0|", tam, "|", to, "|-1|-1|", k, "|", h3, "|", h5, "|", b2, "|", b7, "|", if(ok == 1, "REJ", "SKIP")));
  return(0);
}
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
