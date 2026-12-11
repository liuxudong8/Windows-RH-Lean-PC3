default(parisize,1200000000)
default(parisizemax,2000000000)
default(realprecision,50)
E=ellinit([0,0,1,-1,0])
Lc=lfuncreate(E)
T=ellminimalmodel(ellinit(elltwist(E,-24020)))
R=ellrank(T,2)
pts=R[4]
np=if(type(pts)=="t_VEC",#pts,0)
L2=lfun(lfuntwist(Lc,-24020),1.0,2)
Om=T.omega[1]*if(T.disc>0,2,1)
tam=ellglobalred(T)[3]
Reg=if(np==R[1] && np>0,matdet(ellheightmatrix(T,pts)),-1)
sha=if(Reg>0,L2/(2*Om*Reg*tam),-1)
m=if(sha>0,round(sqrt(sha)),-1)
res=if(sha>0,sha-m^2,-1)
print("37|",-24020,"|",R[1],"|",R[2],"|",np,"|",tam,"|",m,"|",res)
quit
