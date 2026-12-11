default(parisize,600000000);
default(parisizemax,2600000000);
\p 30
E=ellinit([0,1,1,0,0]);
Lc=lfuncreate(E);
v=[-9995,-9983,-9979,-9967,-9959,-9951,-5039,-5027,-5015,-5007,-4991,-4987,-55,-51,-39,-19,-7,-3,-9988,-9940,-9924,-9892,-9876,-9812,-4836,-4772,-4756,-4692,-4676,-4628,-260,-244,-148,-132,-116,-20,-9960,-9912,-9880,-9832,-9768,-9752,-4952,-4936,-4920,-4888,-4792,-4776,-184,-168,-136,-104,-88,-8]; i=1;
while(i<=#v, d=v[i]; Tw=ellminimalmodel(ellinit(elltwist(E,d))); gg=ellglobalred(Tw); Om=Tw.omega[1]*if(Tw.disc>0,2,1); L=lfun(lfuntwist(Lc,d),1); C=Om*sqrt(abs(d)); s=(L/Om)/gg[3]; cs=round(sqrt(abs(s))); print(d,"|",gg[3],"|",C,"|",L/Om,"|",s,"|",Str(exponent(abs(s-cs*cs)))); i++);
quit;
