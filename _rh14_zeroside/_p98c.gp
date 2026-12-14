\\ 98 号 c2：389a1 的外部对照（8 次抽基）
p() =
{
  my(E, Om, tam, Lv, ai, k, r, P1, P2, Reg, sha, b3);
  E = ellinit("389a1");
  Om = E.omega[1] * if(E.disc > 0, 2, 1);
  tam = ellglobalred(E)[3];
  Lv = lfun(E, 1.0, 2);
  ai = [E[1], E[2], E[3], E[4], E[5]];
  for(k = 1, 8,
    r = ellrank(E, 2);
    P1 = r[4][1]; P2 = r[4][2];
    Reg = matdet(ellheightmatrix(E, [P1, P2]));
    sha = Lv / (2 * Om * Reg * tam);
    b3 = cerbad(E, ai, 1, ellglobalred(E)[1], P1, P2, 3, 2000, 30);
    print(k, "  r1,r2,s=", r[1], ",", r[2], ",", r[3], "  Reg=", Reg, "  sha=", sha, "  b3=", b3)
  );
  print("");
  print("已知 389a1: #Sha=1, Reg=0.1524601779...");
}

p();
quit