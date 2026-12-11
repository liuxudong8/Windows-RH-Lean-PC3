\p 120
E=ellinit([0,1,1,0,0]);
an=ellan(E,6000);
N=43; M=6000;
addpt(P1,P2)=my(l,nu,x3,y3); l=(P2[2]-P1[2])/(P2[1]-P1[1]); nu=P1[2]-l*P1[1]; x3=l^2-1-P1[1]-P2[1]; y3=-(l*x3+nu)-1; [x3,y3];
P0=[0,0];
for(k=1,8, print("kP ",k," = ",ellmul(E,P0,k)));
D=[-55,-155,-184];
for(i=1,#D, d=D[i]; bs=[]; for(b=0,4*N-1, if((b^2-d)%(4*N)==0, bs=concat(bs,b))); b=bs[1]; tau=(-b+I*sqrt(-d))/(2*N); q=exp(2*Pi*I*tau); S=sum(n=1,M,an[n]/n*q^n); Q=ellztopoint(E,S); Qc=[conj(Q[1]),conj(Q[2])]; T=addpt(Q,Qc); print("d=",d," b=",b," trace=",T));
quit;