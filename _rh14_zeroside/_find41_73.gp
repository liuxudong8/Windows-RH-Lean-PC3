\p 20
for(c=1,2, N0=[41,73][c]; print("### N=",N0); for(a1=0,1, for(a2=-2,2, for(a3=0,1, for(a4=-10,2, for(a6=-12,12, iferr(s=ellglobalred(ellinit([a1,a2,a3,a4,a6])); if(s[1]==N0, E=ellinit([a1,a2,a3,a4,a6]); print("  ",[a1,a2,a3,a4,a6]," rank=",ellrank(E,1)[1]," w=",ellrootno(E)," tors=",elltors(E)[1])), err, 0)))))));
quit;