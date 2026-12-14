\\ 同一套点：既认证 3-饱和，又算 m
full(ai0, d, tam, C0) =
{
  local(Etw, ai, E, NE, r, P1, P2, k, a, b, S, c, bad, Reg, Om, ind, L2, m2, m);
  Etw = elltwist(ellinit(ai0), d);
  ai = [Etw[1], Etw[2], Etw[3], Etw[4], Etw[5]];
  E = ellinit(Etw);
  NE = ellglobalred(E)[1];
  r = ellrank(E, 2);
  P1 = r[4][1]; P2 = r[4][2];
  bad = 0;
  for(k = 1, 8, a = combos[k][1]; b = combos[k][2]; S = elladd(E, ellmul(E, P1, a), ellmul(E, P2, b)); c = certify(Etw, ai, S, d, NE); if(c == 0, bad = bad + 1));
  Reg = matdet(ellheightmatrix(E, [P1, P2]));
  ind = if(d % 8 == 0, 1, 0);
  Om = C0 * 2^ind / sqrt(abs(d));
  L2 = lfun(E, 1, 2);
  m2 = L2 / (2 * Om * tam * Reg);
  m = sqrt(m2);
  print("d=", d);
  print("  bad=", bad, "   Reg=", Reg);
  print("  Omega=", Om, "  tam=", tam);
  print("  L''(1)=", L2);
  print("  m^2=", m2, "   m=", m);
  if(bad > 0, print("  => 若指数=3: m_true=", 3*m, "  #Sha=", 9*m2));
  if(bad == 0, print("  => 3-饱和，m 即最终值"));
  return(0);
}