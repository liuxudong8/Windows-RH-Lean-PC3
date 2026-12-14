\\ 97 号 v4：修掉「退化素数」漏洞后的 ℓ-饱和证书
\\ 漏洞：当 #E(F_p) = ℓ 时 (N/ℓ) = 1，ellmul 的标量乘为 1 时不作模 p 约化，
\\       直接把有理点原样返回，于是任何组合都被误判为「不可除」。已加两道闸：
\\       (a) 跳过 N = ℓ 的素数；(b) 要求返回点的坐标是 t_INT（真正约化过的点）。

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
  if(acc == 1, print(tag, "|", d, "|", R[1], "|", #R[4], "|", tam, "|", to, "|", m, "|", res, "|", k, "|", h3, "|", h5, "|", b2, "|", b7, "|", d2, "|OK"));
  if(acc == 0, print(tag, "|", d, "|-9|0|", tam, "|", to, "|-1|-1|", k, "|", h3, "|", h5, "|", b2, "|", b7, "|", d2, "|", if(ok == 1, "REJ", "SKIP")));
  return(0);
}

rate(ai0, d, ell, PMAX) =
{
  my(E0, T, ai, NE, R, P1, P2, combos, k, a, b, S, pl, j, p, N, g, A, W, dv, nd, nok, nbad);
  E0 = ellinit(ai0);
  T = ellminimalmodel(ellinit(elltwist(E0, d)));
  ai = [T[1], T[2], T[3], T[4], T[5]];
  NE = ellglobalred(T)[1];
  R = ellrank(T, 2);
  P1 = R[4][1]; P2 = R[4][2];
  combos = vector(ell*ell - 1, k, 0);
  k = 0;
  for(a = 0, ell - 1, for(b = 0, ell - 1, if(a + b > 0, k = k + 1; combos[k] = [a, b])));
  pl = primes(PMAX);
  nok = 0; nbad = 0;
  for(k = 1, #combos,
    a = combos[k][1]; b = combos[k][2];
    S = elladd(T, ellmul(T, P1, a), ellmul(T, P2, b));
    dv = 0; nd = 0;
    for(j = 1, #pl,
      p = pl[j];
      if(d % p != 0, if(NE % p != 0,
        N = iferr(ellcard(T, p), E, 0);
        if(N != 0, if(N % ell == 0, if(N != ell,
          g = iferr(ellgroup(T, p), E, [0]);
          if(#g[1] == 1,
            A = ellinit(ai, p);
            W = iferr(ellmul(A, S, N/ell), E, 0);
            if(type(W) == "t_VEC",
              if(#W == 1, nd = nd + 1; dv = dv + 1);
              if(#W > 1, if(type(W[1]) == "t_INTMOD", nd = nd + 1))
            )
          )
        )))
      ))
    );
    if(nd > 0, if(dv/nd > 0.9, nbad = nbad + 1));
    if(nd > 0, if(dv/nd < 0.6, nok = nok + 1));
    if(nd > 0, print("   combo (", a, ",", b, ")  usable=", nd, "  divisible=", dv, "  rate=", dv/nd));
    if(nd == 0, print("   combo (", a, ",", b, ")  NO usable prime"))
  );
  print("  => certified non-divisible: ", nok, "/", #combos, "   judged divisible: ", nbad);
}

p() =
{
  print("=== 37a1 d=-15611, ell=2");
  rate([0,0,1,-1,0], -15611, 2, 600);
  print("");
  print("=== 37a1 d=-20551, ell=3");
  rate([0,0,1,-1,0], -20551, 3, 600);
  print("");
  print("=== 67a1 d=-22395, ell=3");
  rate([0,1,1,-12,-21], -22395, 3, 600);
}

p();
quit
