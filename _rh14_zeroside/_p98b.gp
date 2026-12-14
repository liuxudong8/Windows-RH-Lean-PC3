\\ 98 号 b：校准 L 值口径与 #Sha 的计算，再用已知曲线验证 S = r2 + s - R
bsd(E, D) =
{
  my(T, Om, tam, to, Lv, R, r, Reg, pts, sha);
  T = E;
  Om = T.omega[1] * if(T.disc > 0, 2, 1);
  tam = ellglobalred(T)[3];
  to = #elltors(T)[1];
  Lv = lfun(T, 1.0, D);
  if(D == 0, return(Lv * to^2 / (Om * tam)));
  r = ellrank(T, 3);
  pts = r[4];
  if(#pts < 2, return(-1));
  Reg = matdet(ellheightmatrix(T, [pts[1], pts[2]]));
  sha = Lv * to^2 / (factorial(D) * Om * Reg * tam);
  return([sha, r[1], r[2], r[3], Reg]);
}

p() =
{
  my(E, r, x);

  print("--- 文档例子 E=[-113^2,0]，rank 0，#Sha=16=(Z/4)^2 ---");
  E = ellinit([-113^2, 0]);
  print("L(1)/ellbsd = ", lfun(E, 1.0) / ellbsd(E), "   (文档说 16)");
  r = ellrank(E);
  print("r1,r2,s = ", r[1], ", ", r[2], ", ", r[3], "  => S = ", r[2] + r[3] - 0);

  print("");
  print("--- 571a1（Cremona 标签，经典 #Sha=4）---");
  E = ellinit("571a1");
  print("conductor = ", ellglobalred(E)[1], "  tors = ", #elltors(E)[1], "  disc<0? ", E.disc < 0);
  print("L(1)/ellbsd = ", lfun(E, 1.0) / ellbsd(E));
  r = ellrank(E, 2);
  print("r1,r2,s = ", r[1], ", ", r[2], ", ", r[3], "  => S = ", r[2] + r[3] - 0);

  print("");
  print("--- 389a1（rank 2, #Sha=1）---");
  E = ellinit("389a1");
  print(bsd(E, 2), "   <- [sha, r1, r2, s, Reg]");

  print("");
  print("--- 37a1 / -15611 ---");
  E = ellinit([0, 0, 1, -1, 0]);
  x = bsd(ellminimalmodel(ellinit(elltwist(E, -15611))), 2);
  print(x, "   <- [sha, r1, r2, s, Reg]");
  print("S = r2 + s - R = ", x[3] + x[4] - x[2]);

  print("");
  print("--- 37a1 / -20551 ---");
  x = bsd(ellminimalmodel(ellinit(elltwist(E, -20551))), 2);
  print(x, "   <- [sha, r1, r2, s, Reg]");
  print("S = r2 + s - R = ", x[3] + x[4] - x[2]);

  print("");
  print("--- 89a1 / -1711 ---");
  E = ellinit([1, -2, 0, 0, 1]);
  x = bsd(ellminimalmodel(ellinit(elltwist(E, -1711))), 2);
  print(x, "   <- [sha, r1, r2, s, Reg]  (Reg 用的是指数 3 的基，故 sha 应为 #Sha/9)");
  print("S = r2 + s - R = ", x[3] + x[4] - x[2]);
}

p();
quit