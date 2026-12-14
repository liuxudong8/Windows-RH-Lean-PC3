\\ 97/98 号 v7：见证率判据 + 基的升级阶梯
\\ 阶梯：effort 2 抽 KMAX 次 → effort 12 抽 1 次 → ellratpoints(500) 点池的最小判定子式
\\ 动机：指数 ℓ 的坏基未必能靠重跑 ellrank 跳出（389a1 八次同一点集）；
\\       而 −1711 在 effort 12 下第一次就给到饱和基（Reg 比 9.000000，sha 从 0.1111 到 1.0000）。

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

\\ 返回 [sat, m, res, Reg, sha, b2, b3, b5, b7]
eval1(T, ai, d, NE, L2, Om, tam, to, P1, P2) =
{
  my(b2, b3, b5, b7, Reg, sha, m, res, sat);
  b2 = cerbad(T, ai, d, NE, P1, P2, 2, 2000, 30);
  b3 = cerbad(T, ai, d, NE, P1, P2, 3, 2000, 30);
  b5 = cerbad(T, ai, d, NE, P1, P2, 5, 5000, 30);
  b7 = 9;
  if(b2 <= 0, if(b3 == 0, if(b5 == 0, b7 = cerbad(T, ai, d, NE, P1, P2, 7, 20000, 20))));
  Reg = matdet(ellheightmatrix(T, [P1, P2]));
  sha = L2 * to * to / (2 * Om * Reg * tam);
  m = round(sqrt(sha));
  res = sha - m * m;
  sat = 1;
  if(b2 > 0, sat = 0);
  if(b3 != 0, sat = 0);
  if(b5 != 0, sat = 0);
  if(b7 > 0, sat = 0);
  if(b7 == -1, sat = 0);
  if(b2 == -1, sat = 0);
  if(Reg <= 0, sat = 0);
  return([sat, m, res, Reg, sha, b2, b3, b5, b7]);
}

bestpair(E, pool) =
{
  my(n, i, j, v, best, bi, bj);
  n = #pool; best = -1; bi = 0; bj = 0;
  for(i = 1, n,
    for(j = i + 1, n,
      v = matdet(ellheightmatrix(E, [pool[i], pool[j]]));
      if(v > 0, if(best < 0, best = v; bi = i; bj = j));
      if(v > 0, if(best > 0, if(v < best, best = v; bi = i; bj = j)))
    )
  );
  return([best, bi, bj]);
}

row(tag, ai0, d, KMAX) =
{
  my(E0, Lc, T, ai, NE, Om, tam, to, L2, k, R, P1, P2, E1, acc, ok, d2, h3, h5, r2, pool, bp, pts, j, npt);
  E0 = ellinit(ai0);
  Lc = lfuncreate(E0);
  T = ellminimalmodel(ellinit(elltwist(E0, d)));
  ai = [T[1], T[2], T[3], T[4], T[5]];
  NE = ellglobalred(T)[1];
  Om = T.omega[1] * if(T.disc > 0, 2, 1);
  tam = ellglobalred(T)[3];
  to = #elltors(T)[1];
  L2 = lfun(lfuntwist(Lc, d), 1.0, 2);
  acc = 0; k = 0; h3 = ""; h5 = ""; ok = 0; r2 = -9; d2 = -9;
  E1 = [0, -1, -1, 0, -1, 9, 9, 9, 9];
  while(k < KMAX && acc == 0,
    k = k + 1;
    R = ellrank(T, 2);
    ok = 0;
    d2 = if(#R >= 3, R[3], -9);
    r2 = R[2];
    if(R[1] == 2, if(#R[4] >= 2, ok = 1));
    if(ok == 1, E1 = eval1(T, ai, d, NE, L2, Om, tam, to, R[4][1], R[4][2]));
    if(ok == 1, h3 = Str(h3, if(k > 1, ";", ""), E1[7]));
    if(ok == 1, h5 = Str(h5, if(k > 1, ";", ""), E1[8]));
    if(ok == 1, if(E1[1] == 1, acc = 1))
  );
  if(acc == 0, if(ok == 1,
    R = ellrank(T, 12);
    r2 = R[2];
    d2 = if(#R >= 3, R[3], -9);
    if(R[1] == 2, if(#R[4] >= 2,
      E1 = iferr(eval1(T, ai, d, NE, L2, Om, tam, to, R[4][1], R[4][2]), E, [0, -1, -1, 0, -1, 9, 9, 9, 9]);
      h3 = Str(h3, ";", E1[7]);
      h5 = Str(h5, ";", E1[8]);
      if(E1[1] == 1, acc = 1)
    ))
  ));
  if(acc == 0, if(ok == 1,
    pts = ellratpoints(T, 200);
    pool = List();
    for(j = 1, #pts, if(#pts[j] == 2, listput(pool, pts[j])));
    npt = #pool;
    if(npt >= 2,
      bp = bestpair(T, pool);
      if(bp[1] > 0,
        E1 = iferr(eval1(T, ai, d, NE, L2, Om, tam, to, pool[bp[2]], pool[bp[3]]), E, [0, -1, -1, 0, -1, 9, 9, 9, 9]);
        h3 = Str(h3, ";", E1[7]);
        h5 = Str(h5, ";", E1[8]);
        if(E1[1] == 1, acc = 1)
      )
    )
  ));
  if(acc == 1, print(tag, "|", d, "|2|", r2, "|", tam, "|", to, "|", E1[2], "|", E1[3], "|", k, "|", h3, "|", h5, "|", E1[6], "|", E1[9], "|", d2, "|OK"));
  if(acc == 0, print(tag, "|", d, "|-9|", r2, "|", tam, "|", to, "|-1|-1|", k, "|", h3, "|", h5, "|9|9|", d2, "|", if(ok == 1, "REJ", "SKIP")));
  return(0);
}

default(timer, 1);
row("389", [0,1,1,-2,0], 1, 2);
row("89", [1,-2,0,0,1], -1711, 2);
row("37", [0,0,1,-1,0], -15611, 2);
row("37", [0,0,1,-1,0], -2879, 2);
quit
