default(parisize,600000000);
one(ai0, d) =
{
  my(E0, T, R);
  E0 = ellinit(ai0);
  T = ellminimalmodel(ellinit(elltwist(E0, d)));
  R = ellrank(T, 2);
  print(d, "|", R[1], "|", R[2], "|", if(#R >= 3, R[3], -9), "|", #R[4]);
}
one([0,1,1,-12,-21], -38495);
quit
