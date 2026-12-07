# -*- coding: utf-8 -*-
"""给 56 号加撤稿标记：插在副标题与正文首段之间。"""
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

P = r'C:\proj2\_rh14_zeroside\56_Lambda实验_从负三点一到正一点八二.docx'
doc = Document(P)

anchor = None
for p in doc.paragraphs:
    if p.text.startswith('一句话：'):
        anchor = p
        break
if anchor is None:
    raise SystemExit('anchor paragraph not found')

TXT = ('【撤稿说明　2026-12-06】本文 §5（t* = 1.82）、§7（2 倍残差）与 §8 第五条作废；'
       '§6 的 u 因子方向待复核。直接追踪 H_t 的零点显示 t ∈ [0, 3] 时前 12 个零点虚部严格为 0，'
       '1.82 是围道半径 R = 12 被 γ₁(t) 追上的位置（t = 1.89997 时 γ₁ = 12），不是零点离轴的边界。'
       '§1 至 §4 与 §9 仍然有效。订正见 57 号。')

p = anchor.insert_paragraph_before()
pf = p.paragraph_format
pf.first_line_indent = Pt(0)
pf.left_indent = Pt(0)
pf.space_before = Pt(6)
pf.space_after = Pt(12)
pf.line_spacing = 1.35
p.alignment = WD_ALIGN_PARAGRAPH.LEFT

r = p.add_run(TXT)
r.font.name = 'Times New Roman'
r.font.size = Pt(11)
r.bold = True
r.font.color.rgb = RGBColor(0, 0, 0)
rPr = r._element.get_or_add_rPr()
rFonts = rPr.find(qn('w:rFonts'))
if rFonts is None:
    rFonts = OxmlElement('w:rFonts')
    rPr.append(rFonts)
rFonts.set(qn('w:eastAsia'), '黑体')
rFonts.set(qn('w:ascii'), 'Times New Roman')
rFonts.set(qn('w:hAnsi'), 'Times New Roman')

doc.save(P)
print('marked', P)