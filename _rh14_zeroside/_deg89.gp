\p 400
E=ellinit([1,-2,0,0,1]);
an=ellan(E,4000);
N=89; M=4000;
addpt(P1,P2)=my(l,nu,x3,y3); if(abs(P1[1]-P2[1])<1e-60, l=(3*P1[1]^2-4*P1[1]-P1[2])/(2*P1[2]+P1[1]); nu=(-P1[1]^3+2)/(2*P1[2]+P1[1]), l=(P2[2]-P1[2])/(P2[1]-P1[1]); nu=(P1[2]*P2[1]-P2[2]*P1[1])/(P2[1]-P1[1])); x3=l^2+l+2-P1[1]-P2[1]; y3=-(l+1)*x3-nu; [x3,y3];
idpt(T)=my(P,best,bd,dd); best=0; bd=1e10; for(k=1,20, P=ellmul(E,[1,0],k); dd=abs(T[1]-P[1])+abs(T[2]-P[2]); if(dd<bd, bd=dd; best=k); P=ellmul(E,[1,0],-k); dd=abs(T[1]-P[1])+abs(T[2]-P[2]); if(dd<bd, bd=dd; best=-k)); [best,bd];
D=[-4,-8,-11,-20,-39,-55,-88,-136,-168,-179];
for(i=1,#D, d=D[i]; bs=[]; for(b=0,4*N-1, if((b^2-d)%(4*N)==0 && (b-d)%2==0, bs=concat(bs,b))); b=bs[1]; tau=(-b+I*sqrt(-d))/(2*N); q=exp(2*Pi*I*tau); S=sum(n=1,M,an[n]/n*q^n); Q=ellztopoint(E,S); XX=Q[1]; YY=Q[2]; h=qfbclassno(d); print("========== d=",d,"  h=",h); if(h==1, T=Q; print("  h=1, point=",T,"  id=",idpt(T)), p=algdep(XX,h); hh=0; for(j=0,h, hh=max(hh,abs(polcoeff(p,j)))); p4=algdep(XX,4); h4=0; for(j=0,4, h4=max(h4,abs(polcoeff(p4,j)))); print("  deg=",poldegree(p),"  H=",hh,"  H(k=4)=",h4); print("  poly=",p); v=vector(h+1); for(j=1,h, v[j]=XX^(j-1)); v[h+1]=YY; rel=lindep(v); r=polroots(p); T=0; eq=0; for(j=1,h, xj=r[j]; yj=0; for(m=1,h, yj=yj+rel[m]*xj^(m-1)); yj=-yj/rel[h+1]; eq=max(eq,abs(yj^2+xj*yj-(xj^3-2*xj^2+1))); if(j==1, T=[xj,yj], T=addpt(T,[xj,yj]))); print("  rel=",rel); print("  eqres=",eq,"  trace=",T,"  id=",idpt(T))));
quit;