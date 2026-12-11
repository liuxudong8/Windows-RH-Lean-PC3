\p 38
V=[[1,-2,0,2,-1],[1,-2,0,0,1]];
for(i=1,2, E=ellinit(V[i]); N=ellglobalred(E)[1]; print("=== ",[E.a1,E.a2,E.a3,E.a4,E.a6]," N=",N," w=",ellrootno(E)," tors=",elltors(E)[1]); print("  ellrank=",ellrank(E,4)); Et=ellinit(elltwist(E,-8)); L1=lfun(lfuncreate(Et),1); print("  twistN=",ellglobalred(Et)[1]," wtw=",ellrootno(Et)," L/Om=",L1/E.omega[1]); bs=[]; for(b=0,4*N-1, if((b^2+8)%(4*N)==0, bs=concat(bs,b))); print("  bs=",bs));
quit;