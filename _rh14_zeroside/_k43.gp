default(parisize,600000000);
default(parisizemax,2600000000);
\p 30
E=ellinit([0,1,1,0,0]);
print("cond=",E.conductor);
print("disc=",E.disc);
print("om1=",E.omega[1]);
Om=E.omega[1]*if(E.disc>0,2,1);
print("Om=",Om);
print("tors=",#elltors(E)[1],"  rank_check L'(1)=",lfun(E,1,1));
Lc=lfuncreate(E);
kap=0.99708;
ds=[-3,-4,-8,-11,-15,-20,-23,-31,-35,-40,-43,-47,-51,-55,-59,-67,-71,-79,-83,-87,-91,-95,-103,-104,-107,-111,-115,-119,-123,-127];
i=1;
while(i<=#ds, d=ds[i]; s=kronecker(d,43); r=lfun(lfuntwist(Lc,d),1)*sqrt(abs(d))/Om; print(d,"|kr=",s,"|r=",r,"|c=",if(r>1e-20,sqrt(r/kap),-1)); i++);
quit;