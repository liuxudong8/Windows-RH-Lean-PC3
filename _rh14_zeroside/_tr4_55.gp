\p 200
E=ellinit([0,1,1,0,0]);
an=ellan(E,6000);
N=43; M=6000;
addpt(P1,P2)=my(l,nu,x3,y3); if(abs(P1[1]-P2[1])<1e-40, l=(3*P1[1]^2+2*P1[1])/(2*P1[2]+1), l=(P2[2]-P1[2])/(P2[1]-P1[1])); nu=P1[2]-l*P1[1]; x3=l^2-1-P1[1]-P2[1]; y3=-(l*x3+nu)-1; [x3,y3];
D=[-55,-155,-184];
for(i=1,#D, d=D[i]; bs=[]; for(b=0,4*N-1, if((b^2-d)%(4*N)==0, bs=concat(bs,b))); b=bs[1]; tau=(-b+I*sqrt(-d))/(2*N); q=exp(2*Pi*I*tau); S=sum(n=1,M,an[n]/n*q^n); Q=ellztopoint(E,S); x=Q[1]; y=Q[2]; p4=algdep(x,4); rel=lindep([1,x,x^2,x^3,y]); print("=== d=",d,"  poly=",p4,"  rel=",rel); r=polroots(p4); T=0; for(j=1,4, xj=r[j]; yj=-(rel[1]+rel[2]*xj+rel[3]*xj^2+rel[4]*xj^3)/rel[5]; if(j==1, T=[xj,yj], T=addpt(T,[xj,yj]))); print("  trace=",T));
quit;