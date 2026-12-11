E=ellinit([0,1,1,0,0]);
an=ellan(E,400);
tau=(-3+I*sqrt(163))/86;
q=exp(2*Pi*I*tau);
S=sum(n=1,400, an[n]/n*q^n);
for(sg=-1,1, w=sg*2*Pi*I*S; y=ellztopoint(E,w); P=elladd(E,y,conj(y)); print("sg=",sg," y=",y," P=",P," h=",if(P==[0],0,ellheight(E,P))));
quit;
