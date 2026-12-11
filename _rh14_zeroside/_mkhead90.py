# -*- coding: utf-8 -*-
"""生成 _build_90.py：复用 89 号的排版头部"""
import io
src = io.open(r'C:\proj2\_rh14_zeroside\_build_89.py', encoding='utf-8').read()
head = src.split('# ============================ 标题 ============================')[0]
head = head.replace("89_eps2不是那个变量.docx", "90_Sel2的第三种意见.docx")
io.open(r'C:\proj2\_rh14_zeroside\_head90.py', 'w', encoding='utf-8').write(head)
print('head chars', len(head))