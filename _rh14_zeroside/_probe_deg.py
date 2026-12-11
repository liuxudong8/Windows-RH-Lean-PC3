from mpmath import mp, mpf, pslq, polyroots
mp.dps = 60

pts = {
 -39:  ('1.7220838057390422450270692121538314622', '2.3848808019957109867575573720816787560'),
 -51:  ('3.5615528128088302749107049279870385132', '-8.1231056256176605498214098559740770270'),
 -91:  ('7.6055512754639892931192212674704959461', '-22.816653826391967879357663802411487838'),
 -123: ('12.403124237432848686488217674621813265', '-45.910934831014970402708761861176346429'),
 -136: ('14.844495432859696487952142110089167065', '-59.590844270871322488133820165820357356'),
 -168: ('22.318786132074697330456880478967560922', '-108.27752686976297046247788143915403032'),
}

for d,(xs,ys) in pts.items():
    x = mpf(xs); y = mpf(ys)
    chk = y*y + y - (x*x*x + x*x)
    print('--- D =', d, ' curve residual =', mp.nstr(chk, 5))
    for n in range(1, 10):
        vec = [x**k for k in range(n, -1, -1)]
        rel = pslq(vec, maxcoeff=10**12, maxsteps=10**7)
        if rel:
            val = sum(c*v for c, v in zip(rel, vec))
            if abs(val) < mpf(10)**(-40):
                print('   degree', n, 'coeffs(high->low)', rel, 'resid', mp.nstr(val, 3))
                rts = polyroots(rel)
                print('   roots:', [mp.nstr(r, 20) for r in rts])
                break
        else:
            continue
    else:
        print('   no minpoly up to degree 9')