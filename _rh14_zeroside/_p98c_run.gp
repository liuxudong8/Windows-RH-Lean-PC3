\\ 97 号 v6：见证率判据（rate criterion）
\\ 与 v5 的区别：v5 只要「第一个证书」就下结论，单个说谎素数即可放行；
\\ v6 对每个组合统计「可用素数 nd」与「判为可除 dv」，只有在 dv/nd > 0.9 时才判该组合可除。
\\ 依据：若 S ∉ ℓE(Q)，则 S̄ ∈ ℓE(F_p) 的素数密度约为 1/ℓ（ℓ=3 时实测 ~0.37，ℓ=2 时实测 ~0.62）；
\\       若 S ∈ ℓE(Q)，则密度恒为 1。两者相差极大，故 0.9 是安全的分界。
\\ 每组合累计到 ND 个可用素数即停，控制成本。

step(E, ai, S, d, NE, p, ell) =
{
  my(N, g, A, W);
  if(d % p == 0, return(0));
  if(NE % p == 0, return(0));
  N = iferr(ellcard(E, p), E, 0);
  if(N == 0, return(0));
  if(N % ell != 0, return(0));
  if(N == ell, return(0));
  g = iferr(ellgroup(E, p), E, [0]);
  if(#g[1] > 1, return(0));
  A = ellinit(ai, p);
  W = iferr(ellmul(A, S, N/ell), E, 0);
  if(type(W) == "t_INT", return(0));
  if(#W == 1, return(-1));
  if(type(W[1]) != "t_INTMOD", return(0));
  return(1);
}

rateone(E, ai, S, d, NE, ell, PMAX, ND) =
{
  my(pl, j, nd, dv, s);
  pl = primes(PMAX); nd = 0; dv = 0;
  for(j = 1, #pl,
    if(nd < ND,
      s = step(E, ai, S, d, NE, pl[j], ell);
      if(s != 0, nd = nd + 1);
      if(s == -1, dv = dv + 1)
    )
  );
  if(nd < ND, return(-1));
  if(10 * dv > 9 * nd, return(-2));
  return(0);
}

cerbad(E, ai, d, NE, P1, P2, ell, PMAX, ND) =
{
  my(a, b, S, c, bad, unk);
  bad = 0; unk = 0;
  for(a = 0, ell - 1,
    for(b = 0, ell - 1,
      if(a + b == 0, next);
      S = elladd(E, ellmul(E, P1, a), ellmul(E, P2, b));
      c = rateone(E, ai, S, d, NE, ell, PMAX, ND);
      if(c == -2, bad = bad + 1);
      if(c == -1, unk = unk + 1)
    )
  );
  if(unk > 0, if(bad == 0, return(-1)));
  return(bad);
}

row(tag, ai0, d, KMAX) =
{
  my(E0, Lc, T, ai, NE, Om, tam, to, L2, k, R, P1, P2, b2, b3, b5, b7, h3, h5, Reg, sha, m, res, acc, ok, d2);
  E0 = ellinit(ai0);
  Lc = lfuncreate(E0);
  T = ellminimalmodel(ellinit(elltwist(E0, d)));
  ai = [T[1], T[2], T[3], T[4], T[5]];
  NE = ellglobalred(T)[1];
  Om = T.omega[1] * if(T.disc > 0, 2, 1);
  tam = ellglobalred(T)[3];
  to = #elltors(T)[1];
  L2 = lfun(lfuntwist(Lc, d), 1.0, 2);
  acc = 0; k = 0; h3 = ""; h5 = ""; ok = 0; R = [0, 0]; b2 = -9; b7 = -9; d2 = -9;
  while(k < KMAX && acc == 0,
    k = k + 1;
    R = ellrank(T, 2);
    ok = 0;
    d2 = if(#R >= 3, R[3], -9);
    if(R[1] == 2, if(#R[4] == 2, ok = 1));
    if(ok == 1, b2 = cerbad(T, ai, d, NE, R[4][1], R[4][2], 2, 2000, 30));
    if(ok == 1, b3 = cerbad(T, ai, d, NE, R[4][1], R[4][2], 3, 2000, 30));
    if(ok == 1, b5 = cerbad(T, ai, d, NE, R[4][1], R[4][2], 5, 5000, 30));
    if(ok == 1, h3 = Str(h3, if(k > 1, ";", ""), b3));
    if(ok == 1, h5 = Str(h5, if(k > 1, ";", ""), b5));
    if(ok == 1, if(b3 == 0, if(b5 == 0, b7 = cerbad(T, ai, d, NE, R[4][1], R[4][2], 7, 20000, 20))));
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
  if(acc == 1, print(tag, "|", d, "|", R[1], "|", #R[4], "|", tam, "|", to, "|", m, "|", res, "|", k, "|", h3, "|", h5, "|", b2, "|", b7, "|", d2, "|OK"));
  if(acc == 0, print(tag, "|", d, "|-9|0|", tam, "|", to, "|-1|-1|", k, "|", h3, "|", h5, "|", b2, "|", b7, "|", d2, "|", if(ok == 1, "REJ", "SKIP")));
  return(0);
}
\\ 98 号 c2：389a1 的外部对照（8 次抽基）
p() =
{
  my(E, Om, tam, Lv, ai, k, r, P1, P2, Reg, sha, b3);
  E = ellinit("389a1");
  Om = E.omega[1] * if(E.disc > 0, 2, 1);
  tam = ellglobalred(E)[3];
  Lv = lfun(E, 1.0, 2);
  ai = [E[1], E[2], E[3], E[4], E[5]];
  for(k = 1, 8,
    r = ellrank(E, 2);
    P1 = r[4][1]; P2 = r[4][2];
    Reg = matdet(ellheightmatrix(E, [P1, P2]));
    sha = Lv / (2 * Om * Reg * tam);
    b3 = cerbad(E, ai, 1, ellglobalred(E)[1], P1, P2, 3, 2000, 30);
    print(k, "  r1,r2,s=", r[1], ",", r[2], ",", r[3], "  Reg=", Reg, "  sha=", sha, "  b3=", b3)
  );
  print("");
  print("已知 389a1: #Sha=1, Reg=0.1524601779...");
}

p();
quit
