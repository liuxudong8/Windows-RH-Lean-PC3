default(parisize,1200000000);
default(parisizemax,2000000000);

probe() =
{
  my(E0, T, k, R, tt);
  E0 = ellinit([0,1,1,-12,-21]);
  T = ellminimalmodel(ellinit(elltwist(E0,-22395)));
  print("ai = ", T[1], " ", T[2], " ", T[3], " ", T[4], " ", T[5]);
  for(k=1,3,
    tt = getwalltime();
    R = ellrank(T,2);
    print("run ", k, "  rank ", R[1], "/", R[2], "  npts ", #R[4], "  ", getwalltime()-tt, " ms");
    print("   P1 = ", R[4][1]);
    if(#R[4]>1, print("   P2 = ", R[4][2]));
  );
}

probe();
quit