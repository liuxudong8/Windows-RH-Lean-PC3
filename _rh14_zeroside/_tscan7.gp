default(parisize,800000000);
default(parisizemax,3000000000);
\p 38
CC=[[0,1,1,0,0],[0,0,1,-1,0],[1,-1,1,0,0],[1,1,1,-2,0],[0,0,1,-2,1],[0,0,1,-5,4],[1,-2,0,0,1],[1,-2,0,2,-1]];
NM=["43a1","37a1","53a1","79a1","163a1","197a1","89a1","83a1"];
for(i=1,#CC, E=ellinit(CC[i]); nm=NM[i]; comp=if(E.disc>0,2,1); Om=E.omega[1]*comp; Lc=lfuncreate(E); r7=lfun(lfuntwist(Lc,-7),1)*sqrt(7)/Om; T=ellinit(elltwist(E,-7)); gt=ellglobalred(T); print(nm,"  comp=",comp,"  OmB=",Om,"  rho7=",r7,"  twistTors=",elltors(T)[1],"  twistTam=",gt[4],"  twistDisc=",T.disc,"  twistCond=",gt[1]));
quit;