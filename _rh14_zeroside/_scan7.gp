default(parisize, 800000000);
default(parisizemax, 3000000000);\p 38
NS=[11,37,43,53,67,79,109,113,163,179,197];
print("N  class  ainv  w  Omega  L(E,chi_-7,1)  rho=sqrt7*L/Omega");
res=[];
for(i=1,#NS, N=NS[i]; e=ellsearch(N); for(j=1,#e, nm=e[j][1]; a=e[j][2]; E=ellinit(a); w=ellrootno(E); Om=E.omega[1]; Lv=iferr(lfun(lfuntwist(lfuncreate(E),-7),1),ERR,-1); rho=if(Lv==-1,-1,Lv*sqrt(7)/Om); print(N,"  ",nm,"  ",a,"  w=",w,"  Om=",Om,"  L=",Lv,"  rho=",rho); if(w==-1 && Lv!=0, res=concat(res,[[N,nm,rho]]))));
print("=== rho table (w=-1 only) ===");
for(i=1,#res, print(res[i][1],"  ",res[i][2],"  rho=",res[i][3]));
quit;
