E0 = ellinit([0,0,1,-1,0]);
d = -95;
Etw = elltwist(E0, d);
print("type(Etw) = ", type(Etw));
ai = [Etw[1], Etw[2], Etw[3], Etw[4], Etw[5]];
print("ai = ", ai);
print("ellcard at 7 = ", ellcard(Etw, 7), "  ellgroup at 7 = ", ellgroup(Etw, 7));
S = [-65, -360];
forprime(p=5,40, if(d % p != 0, N = ellcard(Etw,p); g = ellgroup(Etw,p); Ep = ellinit(ai*Mod(1,p)); n = ellorder(Ep,S); print("p=",p," N=",N," cyc=",g[1]," ord(S)=",n," 3|N=",N%3==0); ));
