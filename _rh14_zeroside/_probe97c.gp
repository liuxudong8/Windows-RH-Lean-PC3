default(parisize,1200000000);
default(parisizemax,2000000000);

probe3(ai0, d) =
{
  my(E0, T, R, N);
  E0 = ellinit(ai0);
  T = ellminimalmodel(ellinit(elltwist(E0, d)));
  R = ellrank(T, 2);
  N = ellglobalred(T)[1];
  print("d=", d, "  N=", N, "  rank ", R[1], "/", R[2], "  npts ", #R[4], "  tam ", ellglobalred(T)[3]);
}

p() =
{
  print("--- 37a1 twist d and 4d");
  probe3([0,0,1,-1,0], -71);
  probe3([0,0,1,-1,0], -284);
  probe3([0,0,1,-1,0], -120);
  probe3([0,0,1,-1,0], -480);
  probe3([0,0,1,-1,0], -95);
  probe3([0,0,1,-1,0], -380);
  probe3([0,0,1,-1,0], -22395);
  probe3([0,0,1,-1,0], -15611);
}

p();
quit