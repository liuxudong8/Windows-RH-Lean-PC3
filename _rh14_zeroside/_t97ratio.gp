\\ 97 号：解码流水线内嵌 ℓ-饱和证书
\\ 用法：driver 把本文件内容 + 一行调用拼成一个 .gp 再跑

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
  return(0);
}

certify(E, ai, S, d, NE, ell) =
{
  my(pl, j);
  pl = primes(800);
  for(j = 1, #pl,
    if(step(E, ai, S, d, NE, pl[j], ell) == 1, return(1))
  );
  return(0);
}

cerbad(E, ai, d, NE, P1, P2, ell) =
{
  my(a, b, S, bad);
  bad = 0;
  for(a = 0, ell - 1,
    for(b = 0, ell - 1,
      if(a + b == 0, next);
      S = elladd(E, ellmul(E, P1, a), ellmul(E, P2, b));
      if(certify(E, ai, S, d, NE, ell) == 0, bad = bad + 1)
    )
  );
  return(bad);
}

row(tag, ai0, d, KMAX) =
{
  my(E0, Lc, T, ai, NE, Om, tam, to, L2, k, R, P1, P2, b3, b5, b7, h3, h5, Reg, sha, m, res, acc, ok);
  E0 = ellinit(ai0);
  Lc = lfuncreate(E0);
  T = ellminimalmodel(ellinit(elltwist(E0, d)));
  ai = [T[1], T[2], T[3], T[4], T[5]];
  NE = ellglobalred(T)[1];
  Om = T.omega[1] * if(T.disc > 0, 2, 1);
  tam = ellglobalred(T)[3];
  to = #elltors(T)[1];
  L2 = lfun(lfuntwist(Lc, d), 1.0, 2);
  acc = 0; k = 0; h3 = ""; h5 = ""; ok = 0; R = [0, 0];
  while(k < KMAX && acc == 0,
    k = k + 1;
    R = ellrank(T, 2);
    ok = 0;
    if(R[1] == 2, if(#R[4] == 2, ok = 1));
    if(ok == 1,
      P1 = R[4][1]; P2 = R[4][2];
      b3 = cerbad(T, ai, d, NE, P1, P2, 3);
      b5 = cerbad(T, ai, d, NE, P1, P2, 5);
      h3 = Str(h3, if(k > 1, ";", ""), b3);
      h5 = Str(h5, if(k > 1, ";", ""), b5);
      if(b3 + b5 == 0,
        Reg = matdet(ellheightmatrix(T, [P1, P2]));
        if(Reg > 0,
          sha = L2 * to * to / (2 * Om * Reg * tam);
          m = round(sqrt(sha));
          res = sha - m * m;
          if(abs(res) < 1e-6, acc = 1);
          if(acc == 0,
            b7 = cerbad(T, ai, d, NE, P1, P2, 7);
            if(b7 == 0, acc = 1)
          )
        )
      )
    )
  );
  if(acc == 1,
    print(tag, "|", d, "|", R[1], "|", #R[4], "|", tam, "|", to, "|", m, "|", res, "|", k, "|", h3, "|", h5, "|OK")
  );
  if(acc == 0,
    print(tag, "|", d, "|-9|0|", tam, "|", to, "|-1|-1|", k, "|", h3, "|", h5, "|", if(ok == 1, "REJ", "SKIP"))
  );
  return(0);
}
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
