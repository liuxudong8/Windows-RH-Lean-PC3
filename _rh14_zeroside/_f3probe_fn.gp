\\ 复现性：同一行连跑 3 次，比较 ellrank 返回的点
rep(ai0, d, n) =
{
  local(E, r, i);
  for(i = 1, n,
    E = ellinit(elltwist(ellinit(ai0), d));
    r = ellrank(E, 2);
    print("run ", i, ":  P1 = ", r[4][1]);
    print("           P2 = ", r[4][2])
  );
  return(0);
}

\\ 从零算 m：m^2 = L''(1)/(2*Omega*tam*Reg)
mm(ai0, d, tam, C0) =
{
  local(E, r, P1, P2, Reg, Om, L2, m2, m, ind);
  E = ellinit(elltwist(ellinit(ai0), d));
  r = ellrank(E, 2);
  P1 = r[4][1]; P2 = r[4][2];
  Reg = matdet(ellheightmatrix(E, [P1, P2]));
  ind = if(d % 8 == 0, 1, 0);
  Om = C0 * 2^ind / sqrt(abs(d));
  L2 = lfun(E, 1, 2);
  m2 = L2 / (2 * Om * tam * Reg);
  m = sqrt(m2);
  print("d=", d, "  Reg=", Reg);
  print("  Omega=", Om, "  tam=", tam);
  print("  L''(1)=", L2);
  print("  m^2 = ", m2, "   m = ", m);
  return(0);
}