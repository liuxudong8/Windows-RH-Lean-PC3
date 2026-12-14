\\ 98 号：核对 R[2] / R[3] 的语义，并用已知曲线校准
\\ 文档（usersch3.tex:32708-32762）：输出 [r1,r2,s,L]，r1<=rank<=r2，
\\ r2 = C - T - s（C=2-Selmer 秩，T=2-挠秩，s=G[2]/2G[4] 的秩），且 C = T + R + S。
p() =
{
  my(E, r, L, sha, C, S);

  print("--- 文档例子：conductor 小、#Sha=16=(Z/4)^2 ---");
  E = ellinit([-113^2, 0]);
  r = ellrank(E);
  print("ellrank = ", r[1], ", ", r[2], ", ", r[3], "   #L=", #r[4]);
  sha = lfun(E, 1, 2) / ellbsd(E);
  print("L(1)/ellbsd = ", sha);
  print("  推 S = r2 + s - R = ", r[2] + r[3] - 0);

  print("");
  print("--- 571a1（经典 #Sha=4 的例子，rank 0）---");
  E = ellinit([0, -1, 1, -929, -10505]);
  print("conductor = ", ellglobalred(E)[1], "  tors = ", #elltors(E)[1]);
  r = ellrank(E, 2);
  print("ellrank = ", r[1], ", ", r[2], ", ", r[3], "   #L=", #r[4]);
  sha = lfun(E, 1, 2) / ellbsd(E);
  print("L(1)/ellbsd = ", sha);
  print("  推 S = r2 + s - R = ", r[2] + r[3] - 0);

  print("");
  print("--- 389a1（rank 2, Sha=1）---");
  E = ellinit([0, 1, 1, -2, 0]);
  print("conductor = ", ellglobalred(E)[1], "  tors = ", #elltors(E)[1]);
  r = ellrank(E, 2);
  print("ellrank = ", r[1], ", ", r[2], ", ", r[3], "   #L=", #r[4]);
  sha = lfun(E, 1, 2) / ellbsd(E);
  print("L(1)/ellbsd = ", sha);

  print("");
  print("--- 本轮两行 ---");
  E = ellinit([0, 0, 1, -1, 0]);
  T = ellminimalmodel(ellinit(elltwist(E, -15611)));
  r = ellrank(T, 3);
  print("37a1 / -15611 : r1,r2,s = ", r[1], ", ", r[2], ", ", r[3], "  #L=", #r[4]);
  print("  N=", ellglobalred(T)[1], "  T(2-挠秩)=", 0, "  R=", r[1]);
  print("  => dim Sha[2] = r2 + s - R = ", r[2] + r[3] - r[1]);
  sha = lfun(lfuntwist(lfuncreate(E), -15611), 1.0, 2) * 1 * 1 / (2 * T.omega[1] * if(T.disc > 0, 2, 1) / 2 / if(T.disc > 0, 2, 1) * 1);
  print("  (bsd 交叉检验见 _p98b.gp)");

  E2 = ellinit([0, 0, 1, -1, 0]);
  T2 = ellminimalmodel(ellinit(elltwist(E2, -20551)));
  r2 = ellrank(T2, 3);
  print("37a1 / -20551 : r1,r2,s = ", r2[1], ", ", r2[2], ", ", r2[3], "  #L=", #r2[4]);
  print("  => dim Sha[2] = ", r2[2] + r2[3] - r2[1]);

  print("");
  print("--- 89a1 / -1711（REJ 行）---");
  E3 = ellinit([1, -2, 0, 0, 1]);
  T3 = ellminimalmodel(ellinit(elltwist(E3, -1711)));
  r3 = ellrank(T3, 3);
  print("r1,r2,s = ", r3[1], ", ", r3[2], ", ", r3[3], "  #L=", #r3[4]);
  print("  => dim Sha[2] = ", r3[2] + r3[3] - r3[1]);
}

p();
quit