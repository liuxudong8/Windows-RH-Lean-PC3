# -*- coding: utf-8 -*-
"""统一负号：把纯数值 run 的前导 ASCII '-' 换成 U+2212，并处理 'z = -x.xx' 这类行内模式"""
import re
from docx import Document

F = r'C:\proj2\_rh14_zeroside\86_第二次判据_43a1复现了.docx'
d = Document(F)
pure = re.compile(r'^-\d+(\.\d+)?$')
cnt = 0


def fix_runs(par):
    global cnt
    for r in par.runs:
        t = r.text
        if pure.match(t):
            r.text = '−' + t[1:]
            cnt += 1
        elif 'z = -' in t or 'OR = -' in t:
            r.text = t.replace('z = -', 'z = −').replace('OR = -', 'OR = −')
            cnt += 1


for p in d.paragraphs:
    fix_runs(p)
for tb in d.tables:
    for row in tb.rows:
        for cell in row.cells:
            for p in cell.paragraphs:
                fix_runs(p)
d.save(F)
print('fixed', cnt)