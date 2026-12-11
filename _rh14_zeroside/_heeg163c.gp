E=ellinit([0,1,1,0,0]); an=ellan(E,400); T=[(-3+I*sqrt(163))/86,(3+I*sqrt(163))/86]; K=[2*Pi*I,-2*Pi*I,2*Pi,-2*Pi,I,-I,1,-1];
for(j=1,2, tau=T[j]; q=exp(2*Pi*I*tau); S=sum(n=1,400, an[n]/n*q^n); for(i=1,8, w=K[i]*S; y=ellztopoint(E,w); print("tau",j," k",i," x=",y[1]," y=",y[2])));
quit;
