default(parisize,1200000000);
default(parisizemax,2000000000);

inspect(ai0, d) =
{
  my(E0, T, R, G, fac, i, p, lr, prod, N);
  E0 = ellinit(ai0);
  T = ellminimalmodel(ellinit(elltwist(E0, d)));
  R = ellrank(T, 2);
  print("ellrank vector length = ", #R);
  print("R[1] = ", R[1], "   R[2] = ", R[2], "   R[3] = ", if(#R >= 3, R[3], "-"));
  G = ellglobalred(T);
  N = G[1];
  print("conductor = ", N);
  print("globalred = ", G);
  fac = factor(N);
  prod = 1;
  for(i = 1, #fac[,1],
    p = fac[i,1];
    lr = elllocalred(T, p);
    print("  p = ", p, "  localred = ", lr, "  c_p = ", lr[4]);
    prod = prod * lr[4]
  );
  print("product of c_p = ", prod, "   (ellglobalred[3] = ", G[3], ")");
  print("omega = ", T.omega[1], "  disc sign = ", sign(T.disc));
}

p() =
{
  print("=== 37a1 d = -15611 (sha read 4)");
  inspect([0,0,1,-1,0], -15611);
  print("");
  print("=== 37a1 d = -20551 (sha read 9)");
  inspect([0,0,1,-1,0], -20551);
  print("");
  print("=== 37a1 d = -95 (control, sha 1)");
  inspect([0,0,1,-1,0], -95);
}

p();
quit