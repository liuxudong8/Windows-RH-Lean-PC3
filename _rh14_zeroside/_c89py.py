import ast, mpmath as mp
from sympy import kronecker_symbol
mp.mp.dps = 30
an = ast.literal_eval(open(r"C:\proj2\_rh14_zeroside\_a89.txt").read().strip())
N = 89
D = [-4, -8, -11, -20, -39, -55, -88, -136, -168, -179]
M = [2, 1, 1, 1, 1, 1, 2, 1, 4, 2]


def L1(d, nterms=20000):
    c = mp.mpf(1) / (mp.sqrt(N) * abs(d))
    s = mp.mpf(0)
    for n in range(1, min(nterms, len(an)) + 1):
        k = kronecker_symbol(d, n)
        if k == 0:
            continue
        s += k * mp.mpf(an[n - 1]) / n * mp.e ** (-2 * mp.pi * n * c)
    return 2 * s


res = {}
for d in D:
    res[d] = L1(d) * mp.sqrt(abs(d))
r0 = res[-8]
print("smoothed-sum check (89a1):")
for d in D:
    print("  d=%-5d r=%-28s r/r(-8)=%-22s c=%s" % (
        d, mp.nstr(res[d], 20), mp.nstr(res[d] / r0, 16), mp.nstr(mp.sqrt(res[d] / r0), 16)))
print()
print("reference L(E,chi_-8,1) from lfuntwist = 1.62588742278538388902")
print("smoothed L(-8)                        =", mp.nstr(L1(-8), 20))
print("rel diff =", mp.nstr(abs(L1(-8) - mp.mpf("1.62588742278538388902")) / mp.mpf("1.62588742278538388902"), 6))