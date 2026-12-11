default(parisize, 800000000);
default(parisizemax, 3000000000);\p 38
CC=[[0,1,1,0,0],[0,0,1,-1,0],[1,-1,1,0,0],[1,1,1,-2,0],[0,0,1,-2,1],[0,0,1,-5,4],[1,-2,0,0,1],[1,-2,0,2,-1]];
NM=["43a1","37a1","53a1","79a1","163a1","197a1","89a1","83a1"];
print("curve  tors  Omega  rho(-7)  rho(-8)  ratio  sqrt(ratio)");
for(i=1,#CC, E=ellinit(CC[i]); nm=NM[i]; t=elltors(E)[1]; Om=E.omega[1]; Lc=lfuncreate(E);
 r7=iferr(lfun(lfuntwist(Lc,-7),1),ERR,0)*sqrt(7)/Om; r8=iferr(lfun(lfuntwist(Lc,-8),1),ERR,0)*sqrt(8)/Om;
 print(nm,"  tors=",t,"  Om=",Om,"  r7=",r7,"  r8=",r8,"  ratio=",r7/r8,"  sqrt=",sqrt(abs(r7/r8))));
quit;
