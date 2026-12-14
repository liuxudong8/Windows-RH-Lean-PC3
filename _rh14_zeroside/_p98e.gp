\\ 98 号 e：−1711 用高 effort 的 ellrank 找池外的点
p() =
{
  my(E, T, k, r, n, Om, tam, to, Lv, P, pool, b, sha);
  E = ellinit([1, -2, 0, 0, 1]);
  T = ellminimalmodel(ellinit(elltwist(E, -1711)));
  Om = T.omega[1] * if(T.disc > 0, 2, 1);
  tam = ellglobalred(T)[3];
  to = #elltors(T)[1];
  Lv = lfun(lfuntwist(lfuncreate(E), -1711), 1.0, 2);
  for(k = 1, 3,
    r = ellrank(T, 12);
    print("effort 12, 第 ", k, " 次:  r=", r[1], ",", r[2], ",", r[3], "  #points=", #r[4]);
    pool = List();
    for(n = 1, #r[4], listput(pool, r[4][n]));
    pool = Vec(pool);
    if(#pool >= 2,
      b = bestpair(T, pool);
      print("   池内最小 det = ", b[1], "   sha = ", Lv * to^2 / (2 * Om * b[1] * tam))
    )
  );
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
  if(bi == 0, return([0, 0, 0]));
  return([best, bi, bj]);
}

p();
quit