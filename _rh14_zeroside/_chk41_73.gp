\p 38
V=["41a1","73a1"];
for(i=1,2, lab=V[i]; E=ellinit(lab); N=ellglobalred(E)[1]; w=ellrootno(E); r=ellrank(E,2)[1]; print("=== ",lab," a=",[E.a1,E.a2,E.a3,E.a4,E.a6]," N=",N," w=",w," rank=",r," split(-8)=",kronecker(-8,N)); Et=ellinit(elltwist(E,-8)); Nt=ellglobalred(Et)[1]; wt=ellrootno(Et); L1=lfun(lfuncreate(Et),1); Om=Et.omega[1]; print("    twist N=",Nt," w=",wt," L(1)=",L1," Om=",Om," L/Om=",L1/Om));
quit;