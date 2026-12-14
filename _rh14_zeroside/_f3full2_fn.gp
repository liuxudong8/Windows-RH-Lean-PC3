\\ 用 PARI 直接给的周期算 m（不用 C0）
full2(ai0, d, tam) =
{
  local(Etw, ai, E, NE, r, P1, P2, k, a, b, S, c, bad, Reg, Om, L2, m2, m, disc);
  Etw = elltwist(ellinit(ai0), d);
  ai = [Etw[1], Etw[2], Etw[3], Etw[4], Etw[5]];
  E = ellinit(Etw);
  NE = ellglobalred(E)[1];
  r = ellrank(E, 2);
  P1 = r[4][1]; P2 = r[4][2];
  bad = 0;
  for(k = 1, 8, a = combos[k][1]; b = combos[k][2]; S = elladd(E, ellmul(E, P1, a), ellmul(E, P2, b)); c = certify(Etw, ai, S, d, NE); if(c == 0, bad = bad + 1));
  Reg = matdet(ellheightmatrix(E, [P1, P2]));
  disc = E.disc;
  Om = E.omega[1];
  if(disc > 0, Om = 2 * Om);
  L2 = lfun(E, 1, 2);
  m2 = L2 / (2 * Om * tam * Reg);
  m = sqrt(m2);
  print("d=", d, "   bad=", bad);
  print("  disc=", disc, "  Omega=", Om);
  print("  Reg=", Reg, "  tam=", tam);
  print("  L''(1)=", L2);
  print("  m^2=", m2, "   m=", m);
  if(bad > 0, print("  => 指数含 3: m_true=", 3*m, "  #Sha=", 9*m2));
  if(bad == 0, print("  => 3-饱和: #Sha=", m2));
  return(0);
}