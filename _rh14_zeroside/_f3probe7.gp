E7 = ellinit([0,0,1,-1,0]*Mod(1,7));
print("type = ", type(E7), " card=", ellcard(E7));
d = -95;
S = [-65, -360];
forprime(p=5,40, if(d % p != 0, Ep = elltwist(ellinit([0,0,1,-1,0]*Mod(1,p)), d); N = ellcard(Ep); g = ellgroup(Ep,1); print("p=",p," N=",N," 3|N=",N%3==0," cyc=",g[1]," #gen=",#g[2]); if(N%3==0 && #g[1]==1, G=g[2][1]; print("   log(S)=",elllog(Ep,S,G)," N=",N); )));
