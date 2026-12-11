# -*- coding: utf-8 -*-
p = r'C:\proj2\_rh14_zeroside\_build_87.py'
s = open(p, encoding='utf-8').read()

old = """    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run(text); set_run_font(r, cn=cn, size=size, bold=bold)
    return p"""
new = """    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    segs = text.split('**')
    for i, seg in enumerate(segs):
        if not seg:
            continue
        r = p.add_run(seg)
        set_run_font(r, cn=cn, size=size, bold=(bold or i % 2 == 1))
    return p"""
assert old in s
s = s.replace(old, new, 1)

s = s.replace("    tab5.append(['', '', '', '', ''])\n", "")
open(p, 'w', encoding='utf-8').write(s)
print('ok')