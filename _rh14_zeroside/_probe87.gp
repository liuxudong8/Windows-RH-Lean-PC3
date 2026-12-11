\p 38
E=ellinit([0,1,1,0,0]); Om=E.omega[1]*if(E.disc>0,2,1);
print("### 43a1  N=",ellconductor(E)," disc=",E.disc," om=",E.omega[1]," Om=",Om," tors=",elltors(E)[1]);
v=[-9832,-9752,-4216,-4072,-88,-8,-9995,-9988,-4855,-4843,-7,-3,-9960,-9880,-5352,-5240,-280,-168,-9951,-9940,-5579,-5567,-395,-295,-9912,-7896,-7080,-5640,-7080,-5640,-6195,-4935,-4935,-6195,-4935]; i=1; while(i<=#v, d=v[i]; Ed=ellinit(elltwist(E,d)); Omd=Ed.omega[1]*if(Ed.disc>0,2,1); print(d,"|",Omd*sqrt(abs(d)),"|",Omd*sqrt(abs(d))/Om,"|",Ed.disc>0); i++);
print("### end 43a1");
E=ellinit([1,-2,0,0,1]); Om=E.omega[1]*if(E.disc>0,2,1);
print("### 89a1  N=",ellconductor(E)," disc=",E.disc," om=",E.omega[1]," Om=",Om," tors=",elltors(E)[1]);
v=[-9979,-9959,-4811,-4808,-8,-4,-9988,-9976,-5320,-5304,-168,-88,-9240,-8932,-4648,-4004,-1624,-728]; i=1; while(i<=#v, d=v[i]; Ed=ellinit(elltwist(E,d)); Omd=Ed.omega[1]*if(Ed.disc>0,2,1); print(d,"|",Omd*sqrt(abs(d)),"|",Omd*sqrt(abs(d))/Om,"|",Ed.disc>0); i++);
print("### end 89a1");
quit;
