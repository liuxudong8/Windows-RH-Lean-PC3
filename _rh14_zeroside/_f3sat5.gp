\\ F3-b: 同一套证书，换素数 ℓ = 5
step5(Etw, ai, S, d, NE, p) =
{
  local(N, g, A, W);
  if(d % p == 0, return(0));
  if(NE % p == 0, return(0));
  N = iferr(ellcard(Etw, p), E, 0);
  if(N == 0, return(0));
  if(N % 5 != 0, return(0));
  g = iferr(ellgroup(Etw, p), E, [0]);
  if(#g[1] > 1, return(0));
  A = ellinit(ai, p);
  W = iferr(ellmul(A, S, N/5), E, 0);
  if(type(W) == "t_INT", return(0));
  if(#W > 1, return(1));
  return(0);
}

certify5(Etw, ai, S, d, NE) =
{
  local(pl, j, r);
  pl = primes(400); r = 0;
  for(j = 1, #pl, if(r == 0, r = step5(Etw, ai, S, d, NE, pl[j])));
  return(r);
}

procrow5(tag, E, Etw, ai, d, NE, P1, P2) =
{
  local(k, a, b, S, bad);
  bad = 0;
  for(k = 1, 8,
    a = combos[k][1]; b = combos[k][2];
    S = elladd(E, ellmul(E, P1, a), ellmul(E, P2, b));
    if(certify5(Etw, ai, S, d, NE) == 0, bad = bad + 1)
  );
  print(tag, "|", d, "|", 8 - bad, "|", bad);
  return(0);
}

run5(tag, ai0, fn) =
{
  local(ds, E0, i, d, Etw, ai, E, r, good, NE);
  E0 = ellinit(ai0);
  ds = readvec(fn);
  for(i = 1, #ds,
    d = ds[i];
    Etw = elltwist(E0, d);
    ai = [Etw[1], Etw[2], Etw[3], Etw[4], Etw[5]];
    E = ellinit(Etw);
    r = ellrank(E, 2);
    good = 0;
    if(r[1] == 2, good = 1);
    if(#r[4] != 2, good = 0);
    NE = iferr(ellglobalred(E)[1], E, 0);
    if(good == 1 && NE == 0, good = 0);
    if(good == 1, procrow5(tag, E, Etw, ai, d, NE, r[4][1], r[4][2]));
    if(good == 0, print(tag, "|", d, "|SKIP|0"))
  );
  return(0);
}