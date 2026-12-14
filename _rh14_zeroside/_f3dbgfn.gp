\\ 单行调试：打印一行 rank-2 的 8 个组合的认证结果
dbg(ai0, d) =
{
  local(Etw, ai, E, NE, r, P1, P2, k, a, b, S, c, bad);
  Etw = elltwist(ellinit(ai0), d);
  ai = [Etw[1], Etw[2], Etw[3], Etw[4], Etw[5]];
  E = ellinit(Etw);
  NE = ellglobalred(E)[1];
  r = ellrank(E, 2);
  print("d=", d, "  rank=", r[1], "  #pts=", #r[4], "  NE=", NE);
  bad = 0;
  P1 = r[4][1]; P2 = r[4][2];
  for(k = 1, 8, a = combos[k][1]; b = combos[k][2]; S = elladd(E, ellmul(E, P1, a), ellmul(E, P2, b)); c = certify(Etw, ai, S, d, NE); if(c == 0, bad = bad + 1); print("   combo(", a, ",", b, ")  cert=", c));
  print("   => bad = ", bad);
  return(0);
}