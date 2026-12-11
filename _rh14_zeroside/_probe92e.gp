default(parisize,1200000000)
default(parisizemax,2000000000)
default(realprecision,40)
E=ellinit([0,0,1,-1,0])
T=ellminimalmodel(ellinit(elltwist(E,-20551)))
pr=factor(abs(T.disc))[,1]
print("d=-20551 bad primes ",pr)
print("tam=",ellglobalred(T)[3]," cond=",ellglobalred(T)[1])
for(i=1,#pr, print("  p=",pr[i]," local=",elllocalred(T,pr[i])))
T2=ellminimalmodel(ellinit(elltwist(E,-15611)))
pr2=factor(abs(T2.disc))[,1]
print("d=-15611 bad primes ",pr2," tam=",ellglobalred(T2)[3])
quit
