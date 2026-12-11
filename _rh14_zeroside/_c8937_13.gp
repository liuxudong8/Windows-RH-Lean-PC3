default(parisize,300000000);
default(parisizemax,1200000000);
E=ellinit([0,0,1,-1,0]);
NC=37;
n=0; t0=getwalltime(); d=-30001;
while(d>=-32500, if(isfundamental(d)&&kronecker(d,NC)==1, n++; Tw=ellminimalmodel(ellinit(elltwist(E,d))); e2=ellrootno(Tw,2); L2=elllocalred(Tw,2); fa=factor(abs(d)); det=""; nm=0; i=1; while(i<=matsize(fa)[1], p=fa[i,1]; ep=ellrootno(Tw,p); cp=elllocalred(Tw,p)[4]; if(ep<0, nm++); det=Str(det,p,":",ep,":",cp,","); i++); print(d,"|",e2,"|",L2[2],"|",L2[4],"|",nm,"|",det); if(n%100==0, print("# n=",n," d=",d))); d--);
print("# DONE n=",n);
quit;
