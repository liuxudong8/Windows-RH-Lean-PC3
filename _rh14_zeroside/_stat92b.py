import os
B = r'C:\proj2\_rh14_zeroside'
ncv = {}
for l in open(os.path.join(B,'_c90_all.res'), encoding='utf-8'):
    q = l.strip().split('|')
    if len(q) >= 3:
        try: ncv[(q[0], int(q[1]))] = int(q[2])
        except: pass
for t, d in [('37',-15611), ('37',-20551), ('37',-2879), ('37',-33695), ('43',-5079), ('89',-1711)]:
    print(t, d, 'nCv=', ncv.get((t, d), 'NA'))
print('nCv=4 rows in 90:', [(k,v) for k,v in ncv.items() if v==4])
