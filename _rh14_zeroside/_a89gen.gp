\p 60
E=ellinit([1,-2,0,0,1]);
an=ellan(E,20000);
write("C:/proj2/_rh14_zeroside/_a89.txt", an);
L=lfuncreate(E);
print("L(E,1)=",lfun(L,1));
print("try lfuntwist int:"); iferr(print(lfun(lfuntwist(L,-8),1)),ERR,print("ERR1 ",ERR));
print("try lfuntwist chi:"); iferr(print(lfun(lfuntwist(L,kronecker(-8,"x")),1)),ERR,print("ERR2 ",ERR));
quit;
