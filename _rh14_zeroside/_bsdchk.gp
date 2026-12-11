default(parisize,800000000);
default(parisizemax,3000000000);
\p 38
CC=[[0,1,1,0,0],[0,0,1,-1,0],[1,-1,1,0,0],[1,1,1,-2,0],[0,0,1,-2,1],[0,0,1,-5,4],[1,-2,0,0,1],[1,-2,0,2,-1]];
NM=["43a1","37a1","53a1","79a1","163a1","197a1","89a1","83a1"];
for(i=1,#CC, E=ellinit(CC[i]); nm=NM[i]; Om=E.omega[1]; g=ellglobalred(E); tam=g[4]; tor=elltors(E)[1]; P=if(tor==1,ellheegner(E),0); reg=if(P==0,0,ellheight(E,P)); Lp=lfun(lfuncreate(E),1,1); print(nm,"  Om=",Om,"  prodTam=",tam,"  tors=",tor,"  reg=",reg,"  Om*reg/T^2=",Om*reg/tor^2,"  L'(1)=",Lp));
quit;