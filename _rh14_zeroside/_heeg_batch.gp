E=ellinit([0,1,1,0,0]);
an=ellan(E,6000);
D=[-3,-7,-8,-19,-20,-39,-51,-55,-88,-91,-104,-115,-116,-119,-123,-132,-136,-148,-151,-155,-159,-163,-168,-179,-184];
for(i=1,25, d=D[i]; r=lift(sqrt(Mod(d,43))); tau=(-r+I*sqrt(-d))/86; q=exp(2*Pi*I*tau); S=sum(n=1,6000,an[n]/n*q^n); y=ellztopoint(E,S); print(d," | b=",r," | ",y));
quit;