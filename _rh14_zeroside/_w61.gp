E43=ellinit([0,1,1,0,0]); E61=ellinit([1,0,0,-2,1]);
D=[-3,-4,-7,-8,-11,-15,-19,-20,-23,-24];
for i=1,10, d=D[i]; print(d," w43=",ellrootno(elltwist(E43,d))," w61=",ellrootno(elltwist(E61,d)));
quit;
