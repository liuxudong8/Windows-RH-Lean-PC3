default(parisize,800000000);
default(parisizemax,2600000000);
\p 38
E=ellinit([0,0,1,-1,0]);
g=ellglobalred(E);
Om=E.omega[1]*if(E.disc>0,2,1);
print("# N=",g[1]," tam=",g[3]," disc=",E.disc," om=",E.omega[1]," Om=",Om);
print("# tors=",elltors(E)[1]," rank(analytic)=",ellanalyticrank(E)[1]);
v=[-4,-7,-8,-11,-15,-19,-20,-23,-24,-31,-35,-39,-40,-43,-47,-51,-55,-56,-59,-67];
i=1;
while(i<=#v, d=v[i]; Tw=ellminimalmodel(ellinit(elltwist(E,d))); gg=ellglobalred(Tw); OmD=Tw.omega[1]*if(Tw.disc>0,2,1); print(d,"|",gg[3],"|",OmD*sqrt(abs(d)),"|",d%4,"|",if(Tw.disc>0,1,0)); i++);
quit;