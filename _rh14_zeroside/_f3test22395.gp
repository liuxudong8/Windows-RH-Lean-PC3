read("_f3sat.gp");
E0 = ellinit([0,1,1,-12,-21]);
ds = [-22395];
for(i=1,#ds,
  d = ds[i];
  Etw = elltwist(E0,d);
  ai = [Etw[1],Etw[2],Etw[3],Etw[4],Etw[5]];
  E = ellinit(Etw);
  NE = ellglobalred(E)[1];
  r = ellrank(E,2);
  print("d=",d," rank=",r[1]," #pts=",#r[4]);
  P1=r[4][1]; P2=r[4][2];
  print("  P1=",P1); print("  P2=",P2);
  for(k=1,8, a=combos[k][1]; b=combos[k][2]; S=elladd(E,ellmul(E,P1,a),ellmul(E,P2,b)); c=certify(Etw,ai,S,d,NE); print("  combo(",a,",",b,") cert=",c));
);
