E=ellinit([0,1,1,0,0]); an=ellan(E,700); D=[-3,-19,-163]; B=[13,29,3];
for(j=1,3, d=D[j]; b=B[j]; tau=(-b+I*sqrt(-d))/86; q=exp(2*Pi*I*tau); S=sum(n=1,700, an[n]/n*q^n); y=ellztopoint(E,S); print("D=",d," b=",b," y=",y," h=",if(y==[0],0,ellheight(E,y))));
print("P=",[0,0]," 2P=",ellmul(E,[0,0],2)," 7P=",ellmul(E,[0,0],7));
quit;
