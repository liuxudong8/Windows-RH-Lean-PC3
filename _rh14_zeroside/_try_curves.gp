\p 20
V=[[0,-1,1,-10,-20],[1,-1,1,-6,5],[1,-1,1,-1,0],[0,1,1,-1,0],[1,0,0,-1,0],[1,-1,0,-1,0],[0,1,1,-2,1],[1,-1,0,-2,4]];
for(i=1,#V, E=ellinit(V[i]); iferr(s=ellglobalred(E); print(V[i]," N=",s[1]," w=",ellrootno(E)," rank=",ellrank(E,1)[1]," tors=",elltors(E)[1]), err, print(V[i]," singular")));
quit;