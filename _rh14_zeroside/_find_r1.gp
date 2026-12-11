\p 20
E43=ellinit([0,1,1,0,0]); print("sanity 43a1: rank(e1)=",ellrank(E43,1)[1]," rank(e2)=",ellrank(E43,2)[1]);
for(a1=0,1, for(a2=-2,2, for(a3=0,1, for(a4=-25,10, for(a6=-30,30, iferr(s=ellglobalred(ellinit([a1,a2,a3,a4,a6])); if(s[1]==41 || s[1]==59 || s[1]==67 || s[1]==83 || s[1]==89, E=ellinit([a1,a2,a3,a4,a6]); print("  ",[a1,a2,a3,a4,a6]," N=",s[1]," w=",ellrootno(E)," rank=",ellrank(E,2)[1]), 0), err, 0))))));
print("SCAN DONE");
quit;