default(parisize,1500000000);
default(parisizemax,3000000000);
\p 200
E=ellinit([1,-2,0,0,1]);
an=ellan(E,4000);
N=89; M=4000;
idpt(T)=my(P,best,bd,dd); best=0; bd=1e10; for(k=1,40, P=ellmul(E,[1,0],k); dd=abs(T[1]-P[1])+abs(T[2]-P[2]); if(dd<bd, bd=dd; best=k); P=ellmul(E,[1,0],-k); dd=abs(T[1]-P[1])+abs(T[2]-P[2]); if(dd<bd, bd=dd; best=-k)); [best,bd];
one(d)=my(bs,b,tau,q,S,Q,XX,h,p,deg,g); bs=[]; for(b=0,4*N-1, if((b^2-d)%(4*N)==0 && (b-d)%2==0, bs=concat(bs,b))); print("  #bs=",#bs," bs=",bs); b=bs[1]; tau=(-b+I*sqrt(-d))/(2*N); q=exp(2*Pi*I*tau); S=sum(n=1,M,an[n]/n*q^n); Q=ellztopoint(E,S); XX=Q[1]; h=qfbclassno(d); print("  Q=",Q,"  idQ=",idpt(Q)); p=algdep(XX,h); deg=poldegree(p); g=poldegree(gcd(p,deriv(p))); print("  deg=",deg,"  repeatedRoots=",g-1,"  minDegCheck=",poldegree(algdep(XX,h-1)));
for(i=1,1, d=-1147; print("d=",d,"  h=",qfbclassno(d)); one(d));
for(i=1,1, d=-1603; print("d=",d,"  h=",qfbclassno(d)); one(d));
for(i=1,1, d=-8; print("d=",d,"  h=",qfbclassno(d)); one(d));
quit;