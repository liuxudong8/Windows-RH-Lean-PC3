import os, re

ROOT = r'F:\F\BSD_GRH_RH\RH_14\lean\src'

SORRY = re.compile(r'\bsorry\b')
AXIOM = re.compile(r'^\s*axiom\s', re.M)
ADMIT = re.compile(r'\badmit\b')

files = []
for dp, _, fn in os.walk(ROOT):
    for f in fn:
        if f.endswith('.lean'):
            files.append(os.path.join(dp, f))

tot = len(files)
sfiles = stot = afiles = atot = dtot = dhom = 0
top = []
axiom_hits = []
admit_hits = []

for i, p in enumerate(files):
    try:
        t = open(p, 'r', encoding='utf-8', errors='ignore').read()
    except Exception:
        continue
    n = len(SORRY.findall(t))
    an = len(AXIOM.findall(t))
    dn = len(ADMIT.findall(t))
    if n:
        sfiles += 1
        stot += n
        top.append((n, p))
    if an:
        afiles += 1
        atot += an
        axiom_hits.append((an, p))
    if dn:
        dtot += dn
        admit_hits.append((dn, p))

print('FILES', tot)
print('SORRY_FILES', sfiles, 'SORRY_OCC', stot)
print('AXIOM_FILES', afiles, 'AXIOM_OCC', atot)
print('ADMIT_OCC', dtot)

top.sort(reverse=True)
print('--- TOP SORRY ---')
for n, p in top[:25]:
    print(n, p.replace(ROOT, '.'))
print('--- AXIOM ---')
axiom_hits.sort(reverse=True)
for n, p in axiom_hits[:15]:
    print(n, p.replace(ROOT, '.'))
print('--- ADMIT ---')
admit_hits.sort(reverse=True)
for n, p in admit_hits[:10]:
    print(n, p.replace(ROOT, '.'))
