\\ 98 号 d：用 ellratpoints 扩点池来修指数 3 的基
\\ 思路：ellrank 的基可能整体落在 3E(Q) 里，重跑未必变；但小高度搜索能找到池外的点。
bestpair(E, pool) =
{
  my(n, i, j, H, best, bi, bj, v);
  n = #pool; best = -1; bi = 0; bj = 0;
  for(i = 1, n,
    for(j = i + 1, n,
      H = ellheightmatrix(E, [pool[i], pool[j]]);
      v = matdet(H);
      if(v > 0, if(best < 0, best = v; bi = i; bj = j));
      if(v > 0, if(best > 0, if(v < best, best = v; bi = i; bj = j)))
    )
  );
  if(bi == 0, return([0, 0, 0]));
  return([best, bi, bj]);
}

try1(label, E, h) =
{
  my(pts, pool, k, b, Om, tam, to, Lv, sha);
  pts = ellratpoints(E, h);
  pool = List();
  for(k = 1, #pts,
    if(#pts[k] == 2,
      if(pts[k][1] != 0, listput(pool, pts[k]));
      if(pts[k][1] == 0, listput(pool, pts[k]))
    )
  );
  pool = Vec(pool);
  print(label, "  h=", h, "  点数=", #pool);
  if(#pool < 2, print("  点太少"); return(0));
  b = bestpair(E, pool);
  print("  最小高度对 det=", b[1], "  取 ", b[2], ",", b[3]);
  if(b[1] <= 0, return(0));
  Om = E.omega[1] * if(E.disc > 0, 2, 1);
  tam = ellglobalred(E)[3];
  to = #elltors(E)[1];
  Lv = lfun(E, 1.0, 2);
  sha = Lv * to^2 / (2 * Om * b[1] * tam);
  print("  => sha = ", sha);
  return(0);
}

p() =
{
  my(E, T);
  print("=== 389a1 ===");
  E = ellinit("389a1");
  try1("389a1", E, 100);

  print("");
  print("=== 89a1 / -1711 ===");
  E = ellinit([1, -2, 0, 0, 1]);
  T = ellminimalmodel(ellinit(elltwist(E, -1711)));
  try1("-1711", T, 500);
}

p();
quit