E=ellinit([0,1,1,0,0]); an=ellan(E,900); D=[-3,-19,-163]; B=[13,29,3];
for(j=1,3, d=D[j]; b=B[j]; tau=(-b+I*sqrt(-d))/86; q=exp(2*Pi*I*tau); S=sum(n=1,900, an[n]/n*q^n); y=ellztopoint(E,S); print("D=",d," y=",y));
quit;
