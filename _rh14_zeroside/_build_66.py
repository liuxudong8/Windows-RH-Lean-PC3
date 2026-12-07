# -*- coding: utf-8 -*-
"""生成 66 号 docx：w/2 没有失效，64 号反例是 P_Delta 的倍数问题"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\66_w2没有失效_64号反例的撤回.docx'

doc = Document()
sec = doc.sections[0]
sec.page_width = Cm(21.0)
sec.page_height = Cm(29.7)
for attr in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
    setattr(sec, attr, Cm(2.5))


def set_run_font(run, cn='宋体', en='Times New Roman', size=12, bold=False):
    run.font.name = en
    run.font.size = Pt(size)
    run.bold = bold
    run.font.color.rgb = RGBColor(0, 0, 0)
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts')
        rPr.append(rFonts)
    rFonts.set(qn('w:eastAsia'), cn)
    rFonts.set(qn('w:ascii'), en)
    rFonts.set(qn('w:hAnsi'), en)


def para(text, cn='宋体', size=12, bold=False, align=None, indent=True,
         before=0, after=0, spacing=1.5):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = spacing
    pf.first_line_indent = Pt(24) if indent else Pt(0)
    if align is not None:
        p.alignment = align
    r = p.add_run(text)
    set_run_font(r, cn=cn, size=size, bold=bold)
    return p


def heading(text, level=2):
    sizes = {1: 15, 2: 13, 3: 12}
    befores = {1: 10, 2: 8, 3: 6}
    afters = {1: 4, 2: 3, 3: 2}
    p = doc.add_paragraph(style='Heading %d' % level)
    pf = p.paragraph_format
    pf.space_before = Pt(befores[level])
    pf.space_after = Pt(afters[level])
    pf.line_spacing = 1.3
    pf.first_line_indent = Pt(0)
    pf.keep_with_next = True
    r = p.add_run(text)
    set_run_font(r, cn='黑体', size=sizes[level], bold=True)
    return p


def formula(text, size=12):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(4)
    pf.space_after = Pt(4)
    pf.line_spacing = 1.3
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    set_run_font(r, cn='宋体', size=size)
    return p


def caption(text, before=4, after=3, keep=True):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = 1.0
    pf.keep_with_next = keep
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    set_run_font(r, cn='宋体', size=10.5)
    return p


def shade(cell, color='D9D9D9'):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), color)
    tcPr.append(shd)


def table(rows, widths=None, header=True, aligns=None, font=9.0):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, row in enumerate(rows):
        tr = t.rows[i]
        trPr = tr._tr.get_or_add_trPr()
        trPr.append(OxmlElement('w:cantSplit'))
        if header and i == 0:
            trPr.append(OxmlElement('w:tblHeader'))
        for j, val in enumerate(row):
            cell = tr.cells[j]
            cell.vertical_alignment = 1
            if widths:
                cell.width = Cm(widths[j])
            p = cell.paragraphs[0]
            pf = p.paragraph_format
            pf.first_line_indent = Pt(0)
            pf.space_before = Pt(1)
            pf.space_after = Pt(1)
            pf.line_spacing = 1.0
            if i == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            elif aligns:
                p.alignment = aligns[j]
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT if j == 0 else WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            set_run_font(r, cn='宋体', size=font, bold=(i == 0))
            if header and i == 0:
                shade(cell)
    return t


L = WD_ALIGN_PARAGRAPH.LEFT
C = WD_ALIGN_PARAGRAPH.CENTER
R = WD_ALIGN_PARAGRAPH.RIGHT

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(8)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('66 号　w/2 没有失效：64 号“反例”的撤回')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('ψ = (w/2)·P_Δ，九个点全对；43a1 的 −19 是 P_Δ = 2P，来自 L/Ω 的比 4')
set_run_font(r, cn='楷体', size=12)

para('一句话：64 号说 w/2 在 −19 上失效，这个判断是错的。错在把 P_Δ 默认成了 P。'
     '实际的分解是 ψ = (w/2)·P_Δ，其中 P_Δ 由 GZ 决定、可以是 2P。'
     '43a1 的 −19 上 P_Δ = 2P，于是 ψ = 1·2P = 2P，一切自洽。九个点没有一个是反例。')

heading('1　64 号错在哪')

para('64 号把“ψ 的倍数”直接当成“w/2”，看到 −19 给 2 倍而 w/2 = 1，就判成反例。'
     '问题出在这一步：ψ 的倍数不是 w/2，是 (w/2) 乘 P_Δ 的倍数。')

para('61a1 与 37a1 上 P_Δ 恰好等于 P，所以两者重合，看起来像“倍数 = w/2”。'
     '43a1 的 −19 上 GZ 右边是 4ĥ(P)，说明 P_Δ = 2P，两个量第一次分开，'
     '而当时没有分开看。')

heading('2　正确的分解')

formula('ψ(τ_H) = (w/2) · P_Δ')

formula('ĥ(P_Δ) = √|Δ| · L(E, χ_Δ, 1) · L′(E,1) / (8π² ‖f‖²)')

para('第一个式子说 ψ 是 P_Δ 的 w/2 倍（τ_H 是 CM 点，稳定化子阶 w/2，ψ 沿短轨道积分带此重数）。'
     '第二个式子是 GZ，它决定 P_Δ 落在 E 的哪个点上——这个点不一定是 P。')

para('所以一个判别式给几倍，取决于两件事：w/2 是多少，P_Δ 是几倍点。'
     '61a1 的 −3：w/2 = 3，P_Δ = P，ψ = 3P。43a1 的 −19：w/2 = 1，P_Δ = 2P，ψ = 2P。')

heading('3　九个点的核对')

caption('表 1　ψ = (w/2)·P_Δ 的九点核对')
table([
    ['曲线', 'Δ', 'w/2', 'GZ rhs / ĥ(P)', 'P_Δ', 'ψ', '核对'],
    ['61a1', '−3', '3', '1', 'P', '3P', '3 = 3×1'],
    ['61a1', '−4', '2', '1', 'P', '2P', '2 = 2×1'],
    ['37a1', '−3', '3', '1', 'P', '3P', '3 = 3×1'],
    ['37a1', '−4', '2', '1', 'P', '2P', '2 = 2×1'],
    ['37a1', '−7', '1', '1', 'P', 'P', '1 = 1×1'],
    ['43a1', '−3', '3', '1', 'P', '3P', '3 = 3×1'],
    ['43a1', '−7', '1', '1', 'P', 'P', '1 = 1×1'],
    ['43a1', '−8', '1', '1', 'P', '−P', '1 = 1×1'],
    ['43a1', '−19', '1', '4', '2P', '2P', '2 = 1×2'],
], widths=[2.0, 1.6, 1.8, 3.6, 2.0, 2.4, 3.2], aligns=[C, C, C, C, C, C, C], font=8.5)

para('九行全对。前三列与第六列是 62、63 号的旧数据，第四列是 GZ 的比值，第五列由它反推，'
     '第七列是乘法核对。没有一行需要特殊处理。')

heading('4　−19 的 P_Δ 为什么是 2P')

para('GZ 右边是 4ĥ(P)，所以 P_Δ = 2P。这个 4 不是算术异常，是 L 值与 twist 周期的整数比：')

caption('表 2　43a1 的两个 twist 的 L/Ω')
table([
    ['Δ', 'Ω_Δ', 'L(E,χ_Δ,1)', 'L/Ω', '相对 −3'],
    ['−3', '1.5740674722', '3.1481349443', '2.0000000000', '1'],
    ['−19', '0.6254709897', '5.0037679178', '8.0000000000', '4'],
], widths=[1.8, 4.0, 4.0, 3.4, 2.4], aligns=[C, C, C, C, C])

para('两个 L/Ω 都是整数，比值恰好 4。GZ 的公式里没有 Ω，所以这个 4 直接进右边，'
     '把 ĥ 从 ĥ(P) 抬到 4ĥ(P)。')

para('对照 61a1 的 −19：√19·L 与它的 K 逐位相同，GZ 右边就是 ĥ(P)，所以 P_Δ = P。'
     '同一条判别式，两条曲线的 P_Δ 不同，是因为 L(E,χ₋₁₉,1)/Ω 的整数值不同。')

para('还有一个旁证：43a1 的 Ω_{−19} = 0.62547 只有 Ω_{−3} = 1.57407 的 0.397 倍，'
     '而 Ω 越小，L/Ω 越大。4 这个数完全由 twist 的局部周期行为决定，与 w 无关。')

heading('5　结论')

para('一、64 号的“w/2 失效”判断撤回。ψ = (w/2)·P_Δ，九个点全对。')
para('二、43a1 的 −19 给 2 倍，是因为 P_Δ = 2P，不是因为 w/2 变成 2。')
para('三、P_Δ = 2P 的来源是 L(E,χ₋₁₉,1)/Ω_{−19} = 8，恰为 L(E,χ₋₃,1)/Ω_{−3} = 2 的四倍。')
para('四、62 号、63 号的结论全部成立，不需要修改；需要修改的只是 64 号与 65 号里“反例”的定性。')
para('五、w/2 是 ψ 与 P_Δ 之间的归一化因子，不是 ψ 的绝对倍数。这是本轮回过头看才看清的。')

para('把话说直：64 号那一段“九个点八个对一个错”是错的，实际是九个全对，'
     '只是当时少了一个变量——P_Δ 自己也会翻倍。')
para('65 号的 h=2 trace 检验没有白做：它正面确认了 P_Δ 的类数结构正常，'
     '正是这个确认让我们敢把 −19 的现象从“重数问题”移到“L 值问题”。')

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(18)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('全文完')
set_run_font(r, cn='宋体', size=10.5)

doc.save(OUT)
print('saved', OUT)