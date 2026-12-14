\\ 98 号：只取 [r1, r2, s, #points]，不算证书
rkrow(tag, ai0, d) =
{
  my(E0, T, R, s);
  E0 = ellinit(ai0);
  T = ellminimalmodel(ellinit(elltwist(E0, d)));
  R = ellrank(T, 2);
  s = if(#R >= 3, R[3], -9);
  print(tag, "|", d, "|", R[1], "|", R[2], "|", s, "|", #R[4]);
  return(0);
}