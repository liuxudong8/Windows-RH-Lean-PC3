p() =
{
  my(E, k, r, Om, tam, to, Lv, P1, P2, Reg);
  E = ellinit("389a1");
  Om = E.omega[1] * if(E.disc > 0, 2, 1);
  tam = ellglobalred(E)[3];
  to = #elltors(E)[1];
  Lv = lfun(E, 1.0, 2);
  for(k = 1, 3,
    r = ellrank(E, 12);
    print("draw ", k, ":  r=", r[1], ",", r[2], ",", r[3], "  #pts=", #r[4]);
    if(#r[4] >= 2,
      P1 = r[4][1]; P2 = r[4][2];
      Reg = matdet(ellheightmatrix(E, [P1, P2]));
      print("   Reg=", Reg, "  sha=", Lv * to^2 / (2 * Om * Reg * tam), "  P1=", P1)
    )
  );
}

p();
quit