E = ellinit([1,0,0,-2,1]);
D = [-3,-7,-8,-20,-19];
for(i=1,5, d=D[i]; Ed=elltwist(E,d); l=ellL1(Ed,1); print(d," | L=",l," | K=",sqrt(abs(d))*l));
quit;
