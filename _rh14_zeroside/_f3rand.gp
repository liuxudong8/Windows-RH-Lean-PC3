E0 = ellinit([0,1,1,-12,-21]);
for(run=1,3,
  E = ellinit(elltwist(E0,-22395));
  r = ellrank(E,2);
  print("run",run,"  P1=",r[4][1]);
  print("       P2=",r[4][2]);
);
