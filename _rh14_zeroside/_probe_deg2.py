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
    print('--- D =', d, ' residual =', mp.nstr(y*y+y-(x**3+x*x), 3))
    found = False
    for n in range(1, 7):
        vec = [x**k for k in range(n, -1, -1)]
        for mc in (10**4, 10**5, 10**6, 10**7):
            try:
                rel = pslq(vec, maxcoeff=mc, maxsteps=20000)
            except Exception:
                rel = None
            if rel:
                val = sum(c*v for c, v in zip(rel, vec))
                if abs(val) < mpf(10)**(-40):
                    print('   degree', n, 'maxcoeff', mc, 'coeffs', rel)
                    try:
                        rts = polyroots(rel, maxsteps=400)
                        print('   roots:', [mp.nstr(r, 22) for r in rts])
                    except Exception as e:
                        print('   polyroots failed:', e)
                    found = True
                    break
        if found:
            break
    if not found:
        print('   none up to deg 6')