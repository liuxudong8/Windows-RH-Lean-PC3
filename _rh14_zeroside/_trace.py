from mpmath import mp, mpf, mpc, polyroots, sqrt
from fractions import Fraction
from itertools import product
mp.dps = 50

def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if abs(x1 - x2) < mpf(10)**(-30):
        if abs(y1 - y2) < mpf(10)**(-30):
            lam = (3*x1*x1 + 2*x1) / (2*y1 + 1)
        else:
            return None
    else:
        lam = (y2 - y1) / (x2 - x1)
    x3 = lam*lam - x1 - x2 - 1
    y3 = lam*(x1 - x3) - y1 - 1
    return (x3, y3)

def mP(m):
    E = ellP
    return None

# multiples table (x,y) as Fractions
mults = {
 1:(0,0), 2:(-1,-1), 3:(1,-2), 4:(2,3), 5:(Fraction(-3,4),Fraction(1,8)),
 6:(Fraction(-2,9),Fraction(-28,27)), 7:(21,-99), 8:(Fraction(11,49),Fraction(20,343)),
 9:(Fraction(-140,121),Fraction(-931,1331)), 10:(Fraction(209,400),Fraction(-10527,8000)),
 11:(Fraction(1740,361),Fraction(76400,6859)), 12:(Fraction(-3629,7569),Fraction(71117,658503)),
 13:(Fraction(-17139,36481),Fraction(-7705242,6967871)), 14:(Fraction(194438,38809),Fraction(-97805561,7645373)),
}

pts = {
 -39:  ('1.7220838057390422450270692121538314622', '2.3848808019957109867575573720816787560', [1,-1,-1,-1,1]),
 -51:  ('3.5615528128088302749107049279870385132', '-8.1231056256176605498214098559740770270', [1,-3,-2]),
 -91:  ('7.6055512754639892931192212674704959461', '-22.816653826391967879357663802411487838', [1,-8,3]),
 -123: ('12.403124237432848686488217674621813265', '-45.910934831014970402708761861176346429', [1,-12,-5]),
 -136: ('14.844495432859696487952142110089167065', '-59.590844270871322488133820165820357356', [1,-16,17,2,4]),
 -168: ('22.318786132074697330456880478967560922', '-108.27752686976297046247788143915403032', [1,-24,36,36,-45]),
}

for d,(xs,ys,poly) in pts.items():
    x0 = mpf(xs); y0 = mpf(ys)
    roots = polyroots(poly)
    n = len(roots)
    print('=== D =', d, ' deg', n, ' roots', [mp.nstr(r,10) for r in roots])
    hits = []
    for signs in product([0,1], repeat=n):
        S = None
        for r, s in zip(roots, signs):
            rad = sqrt(1 + 4*r**3 + 4*r**2)
            yi = (-1 + rad)/2 if s == 0 else (-1 - rad)/2
            S = add(S, (mpc(r), mpc(yi)))
        if S is None: continue
        x3, y3 = S
        if abs(mpc(x3).imag) < mpf(10)**(-25) and abs(mpc(y3).imag) < mpf(10)**(-25):
            xr = mpf(mpc(x3).real)
            for m,(X,Y) in mults.items():
                if abs(xr - mpf(Fraction(X).numerator)/mpf(Fraction(X).denominator)) < mpf(10)**(-18):
                    hits.append((signs, m, abs(xr - mpf(Fraction(X).numerator)/mpf(Fraction(X).denominator))))
                    break
    uniq = {}
    for signs, m, err in hits:
        uniq.setdefault(m, []).append((signs, err))
    for m, lst in sorted(uniq.items()):
        print('   -> sum = %dP   (matches: %d, min err %.2e)' % (m, len(lst), min(e for _, e in lst)))
    if not uniq:
        print('   -> no rational hit')