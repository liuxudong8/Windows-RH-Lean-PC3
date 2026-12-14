d = -95;
E = ellinit([0,0,0,-d^2,0]);
print("conductor = ", ellglobalred(E)[1], "  tors = ", elltors(E)[1]);
r = ellrank(E,2);
print("ellrank = ", r[1], " ", r[2], "  #pts = ", #r[4]);
P1 = r[4][1]; P2 = r[4][2];
print("P1 = ", P1); print("P2 = ", P2);
forprime(p=5,60, if(ellglobalred(E)[1] % p != 0, Ep=ellinit(E,p); gr=ellgroup(Ep); print("p=",p," card=",ellcard(Ep)," group=",gr[1]," gens=",#gr[2])));
