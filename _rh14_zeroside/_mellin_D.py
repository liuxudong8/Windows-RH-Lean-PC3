import ast
from mpmath import mp, mpf, exp, pi, sqrt
mp.dps = 40

a = ast.literal_eval(open(r'C:\proj2\_rh14_zeroside\_a43.txt').read())
N = 43
def kron(D, n):
    # Kronecker symbol (D/n) for D fundamental, via mpmath-free integer routine
    def jacobi(a, n):
        a %= n; res = 1
        while a:
            while a % 2 == 0:
                a //= 2
                if n % 8 in (3, 5): res = -res
            a, n = n, a
            if a % 4 == 3 and n % 4 == 3: res = -res
            a %= n
        return res if n == 1 else 0
    Dd = D
    if n == 1: return 1
    sign = 1
    if Dd < 0:
        Dd = -Dd
        if n % 4 == 3: sign = -1
    return sign * jacobi(Dd, n)

for D in (-3, -8, -7, -19, -163):
    c = mpf(1)/(abs(D)*sqrt(N))
    S = mpf(0)
    for n in range(1, len(a)+1):
        chi = kron(D, n)
        if chi == 0: continue
        S += chi*a[n-1]/n*exp(-2*pi*n*c)
    L = 2*S
    print('D=%5d  L_mellin=%s' % (D, mp.nstr(L, 30)))