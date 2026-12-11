import glob, os
B=r'C:\proj2\_rh14_zeroside'
rows=[]
for fn in sorted(glob.glob(os.path.join(B,'_c93_s*.res'))):
    for l in open(fn,encoding='utf-8',errors='ignore'):
        q=l.strip().split('|')
        if len(q)==6 and q[0].startswith('-') and q[1]=='1':
            try: rows.append((int(q[0]), int(q[3]), int(q[2])))
            except: pass
n=len(rows)
tot=sum(1 for d,cs,cv in rows if cs>1)
p2=sum(1 for d,cs,cv in rows if cv>=2)
p3=sum(1 for d,cs,cv in rows if cs%3==0)
both=sum(1 for d,cs,cv in rows if cs>1 and cs%3!=0 and cv<2)
print('67a1 n=%d  total=%.2f%%  2part=%.2f%%  3part=%.2f%%  only3=%.2f%%' % (n,100*tot/n,100*p2/n,100*p3/n,100*both/n))
