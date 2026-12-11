# -*- coding: utf-8 -*-
p = r'C:\proj2\_rh14_zeroside\_build_86.py'
s = open(p, encoding='utf-8').read()

# 1) 表后加一个 6pt 的空段做间距
old = """            if i == 0:
                shade(cell)"""
new = """            if i == 0:
                shade(cell)
    sp = doc.add_paragraph(); spf = sp.paragraph_format
    spf.space_before = Pt(0); spf.space_after = Pt(0); spf.line_spacing = 1.0
    spf.first_line_indent = Pt(0)
    sr = sp.add_run(''); set_run_font(sr, size=6)"""
assert old in s
s = s.replace(old, new, 1)

# 2) 列宽
pairs = [
 ("table(t2_, widths=[1.8, 2.0, 2.0, 2.0, 2.0, 1.8, 1.4, 1.4], font=8.5)",
  "table(t2_, widths=[1.7, 1.6, 1.8, 1.6, 1.8, 1.5, 1.2, 2.3], font=8.5)"),
 ("table(t4_, widths=[2.2, 1.6, 2.6, 2.6, 1.8, 1.4, 1.4], font=9.0)",
  "table(t4_, widths=[1.9, 1.4, 2.5, 2.5, 1.6, 1.2, 2.3], font=9.0)"),
 ("table(t1_, widths=[2.2, 2.4, 2.0, 3.2, 3.6])",
  "table(t1_, widths=[2.4, 2.6, 2.0, 3.4, 3.8])"),
 ("widths=[2.0, 2.6, 2.2, 2.4, 2.2, 2.4, 1.6], font=8.5)",
  "widths=[2.2, 2.6, 2.0, 2.2, 2.0, 2.2, 1.4], font=8.5)"),
 ("table(t3_, widths=[1.4, 2.4, 2.4, 2.4, 2.4, 2.4, 2.4], font=8.5)",
  "table(t3_, widths=[1.2, 2.3, 2.3, 2.3, 2.3, 2.3, 2.3], font=8.5)"),
 ("table(t6_, widths=[1.8, 4.0, 4.0, 1.8, 1.4, 1.6], font=9.0)",
  "table(t6_, widths=[1.5, 3.8, 3.8, 1.5, 1.2, 1.4], font=9.0)"),
]
for a, b in pairs:
    if a not in s:
        print('MISS:', a[:40])
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)
print('ok')