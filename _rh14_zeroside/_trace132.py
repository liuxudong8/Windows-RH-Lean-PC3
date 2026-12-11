from mpmath import mp, mpf, mpc, polyroots, sqrt
from fractions import Fraction
from itertools import product
mp.dps = 40

def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if abs(x1 - x2) < mpf(10)**(-25):
        if abs(y1 - y2) < mpf(10)**(-25):
            lam = (3*x1*x1 + 2*x1) / (2*y1 + 1)
        else:
            return None
    else:
        lam = (y2 - y1) / (x2 - x1)
    x3 = lam*lam - x1 - x2 - 1
    y3 = lam*(x1 - x3) - y1 - 1
    return (x3, y3)

mults = {
 1:(0,0), 2:(-1,-1), 3:(1,-2), 4:(2,3), 5:(Fraction(-3,4),Fraction(1,8)),
 6:(Fraction(-2,9),Fraction(-28,27)), 7:(21,-99),
}

# -132 : (x^2+x+6)^2 - 11(x+1)^2 = 0
poly = [1, 2, 2, -10, 25]
roots = polyroots(poly)
print('roots:', [mp.nstr(r, 14) for r in roots])
found = set()
for signs in product([0,1], repeat=4):
    S = None
    for r, sg in zip(roots, signs):
        rad = sqrt(1 + 4*r**3 + 4*r**2)
        yi = (-1 + rad)/2 if sg == 0 else (-1 - rad)/2
        S = add(S, (r, yi))
    if S is None: continue
    x3, y3 = S
    if abs(mpc(x3).imag) < mpf(10)**(-18) and abs(mpc(y3).imag) < mpf(10)**(-18):
        xr = mpf(mpc(x3).real)
        for m,(X,Y) in mults.items():
            Xv = mpf(Fraction(X).numerator)/mpf(Fraction(X).denominator)
            if abs(xr - Xv) < mpf(10)**(-12):
                found.add(m)
print('D=-132 trace hits:', sorted(found), ' analytic c=3')