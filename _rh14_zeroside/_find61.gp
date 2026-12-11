for(a1=0,1,for(a2=-1,1,for(a3=0,1,for(a4=-2,2,for(a6=-1,1,
  iferr(
    E=ellinit([a1,a2,a3,a4,a6]);
    if(ellglobalred(E)[1]==61, print([a1,a2,a3,a4,a6], " disc=", E.disc, " root=", ellrootno(E))),
    ERR, 0
  )
))))));