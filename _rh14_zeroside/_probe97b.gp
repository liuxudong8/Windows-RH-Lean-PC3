default(parisize,1200000000);
default(parisizemax,2000000000);

probe2(ai0, d, eff) =
{
  my(E0, T, R, t0);
  E0 = ellinit(ai0);
  T = ellminimalmodel(ellinit(elltwist(E0, d)));
  t0 = getwalltime();
  R = ellrank(T, eff);
  print("eff=", eff, "  rank ", R[1], "/", R[2], "  npts ", #R[4], "  ", getwalltime()-t0, " ms");
}

p() =
{
  print("--- d=-71");
  probe2([0,0,1,-1,0], -71, 2);
  probe2([0,0,1,-1,0], -71, 4);
  probe2([0,0,1,-1,0], -71, 8);
  probe2([0,0,1,-1,0], -71, 16);
  print("--- d=-120");
  probe2([0,0,1,-1,0], -120, 4);
  probe2([0,0,1,-1,0], -120, 8);
  print("--- d=-6539");
  probe2([0,0,1,-1,0], -6539, 4);
  probe2([0,0,1,-1,0], -6539, 8);
}

p();
quit