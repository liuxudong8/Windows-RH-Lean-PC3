# -*- coding: utf-8 -*-
"""生成 43 号 docx：最小非零散布——间隙的下界与两处瓶颈的不重合"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\43_最小非零散布.docx'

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
    pf.space_before = Pt(3)
    pf.space_after = Pt(3)
    pf.line_spacing = 1.3
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    set_run_font(r, cn='宋体', size=size)
    return p


def caption(text, before=4, after=3):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = 1.0
    pf.keep_with_next = True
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


def table(rows, widths=None, header=True, aligns=None):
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
            set_run_font(r, cn='宋体', size=10.5, bold=(i == 0))
            if header and i == 0:
                shade(cell)
    return t


L = WD_ALIGN_PARAGRAPH.LEFT
C = WD_ALIGN_PARAGRAPH.CENTER
R = WD_ALIGN_PARAGRAPH.RIGHT

# ================= 正文 =================
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(8)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('43 号　最小非零散布：间隙的下界与不重合的瓶颈')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('一条取值域、七个构型、一条“难度不单调”的判词；订正 0.875')
set_run_font(r, cn='楷体', size=12)

para('一句话：斜率间隙与散布之比恒在 [1/k, (k−1)/k] 内，最小正间隙是 1/k = 0.125，构型为 x = (1, …, 1, 0)；而 (III.69) 的余量恰在散布为零处最小、随散布单调增。两处极小点不重合，故 (M) 没有单一最坏构型——造极端点这条路线到此为止。')

heading('1　问题')
para('上一轮的问题是：散布取最小的非零值时，(M) 有多松。本轮把它拆成两个可计算的量——(II.44) 给出的斜率间隙 gap（工具的信息量），与 (III.69) 给出的阶乘侧余量。两个量对散布 s = x₁ − x_k 的依赖方向相反，这一点是本轮的结论。')
para('(M) 本身仍是 42 号 §1 的那句话：每个格子上的素数计数与期望之差可求和到 E。下面两节只谈工具与余量，不谈 P − M。')

heading('2　取值域：一条公式')
para('间隙的定义见 42 号 §2，可改写成散布的加权平均：')
formula('gap = x₁ − (1/k)Σ x_i = (1/k) Σ_i (x₁ − x_i)', size=11)
para('(c) 给 x 整数、非增（41 号 §2：x_i = u_i − U_i，(c) 即 x_i ≥ y_i ≥ x_{i+1}；整数来自 A⁺ 是 partition），故每一项满足 0 ≤ x₁ − x_i ≤ s，于是')
formula('1/k ≤ gap / s ≤ (k−1)/k', size=12)
para('两端各由唯一构型取到：下端 x = (s, …, s, 0)，全部落差压进最后一步；上端 x = (s, 0, …, 0)，全部压进第一步。换句话说，间隙与散布之比被夹在长度 (k−2)/k 的区间里，k = 8 时即 [0.125, 0.875]。')
para('枚举核验（k = 8）：s = 1 有 7 个构型，s = 2 有 28 个，s = 3 有 84 个；gap 的 min/max 分别为 0.1250/0.8750、0.2500/1.7500、0.3750/2.6250，与公式逐位相符。')

heading('3　s = 1 的七个构型')
caption('表 1　散布 s = 1 的七个构型与间隙（k = 8）')
table([
    ('构型 x', '等于 x_k 的项数', '间隙', '间隙 / 散布'),
    ('(1, 0, 0, 0, 0, 0, 0, 0)', '7', '0.8750', '0.875'),
    ('(1, 1, 0, 0, 0, 0, 0, 0)', '6', '0.7500', '0.750'),
    ('(1, 1, 1, 0, 0, 0, 0, 0)', '5', '0.6250', '0.625'),
    ('(1, 1, 1, 1, 0, 0, 0, 0)', '4', '0.5000', '0.500'),
    ('(1, 1, 1, 1, 1, 0, 0, 0)', '3', '0.3750', '0.375'),
    ('(1, 1, 1, 1, 1, 1, 0, 0)', '2', '0.2500', '0.250'),
    ('(1, 1, 1, 1, 1, 1, 1, 0)', '1', '0.1250', '0.125'),
], widths=[6.4, 3.6, 2.6, 3.0], aligns=[L, C, C, C])
para('散布为 1 时 gap 恰等于 x 中等于 x_k 的项数除以 k，故七个构型等差、公差 1/k。这也是“散布小”与“间隙小”唯一擦肩的地方：gap 的下端随 s 线性上升（s/k），而 s 只能取整数，所以全局最小正间隙就是 s = 1 的下端，即 1/k。', before=4)

heading('4　最小正间隙的构型')
para('取到 1/k 的构型拆开是：x = (1, …, 1, 0)，y = (1, …, 1, y_{k−1})，y_{k−1} ∈ {0, 1}；端点 a_t = x₁ = 1、b_t = −x_k = 0、Δ = y₁ = 1，与 40 号恒等式 a_t + b_t = x₁ − x_k = 1 一致。度数 ν = (W+1, …, W+1, W)：前 k−1 项抬到 W+1，末项落 W。')
para('形状只有两种，取决于 y_{k−1}：')
para('y_{k−1} = 1 时 λ = ((W+δ+1)^{k−1})，是纯矩形，e_{k−1} = W+δ；', indent=True)
para('y_{k−1} = 0 时 λ = (W+δ+1, (W+δ)^{k−2})，首行多一格，e_{k−2} = 1、e_{k−1} = W+δ。', indent=True)
para('两种 λ 给同一个 ν、同一个 gap。故最小正间隙由恰好两个格形状取到——这是 41 号反解公式的直接读数：λ 少差一格，e 就多出一个 1。')

heading('5　反效果：(III.69) 不在这里最紧')
caption('表 2　两处极端点上的 (III.69)（k = 8，j = 1，δ = 0）')
table([
    ('构型', 'W', '(III.69) 左端', '界 h(ν₁)', '余量'),
    ('最小点　s = 0', '10', '−37.6719', '13.0259', '50.70'),
    ('最小正间隙　s = 1', '10', '−39.6156', '15.3768', '55.00'),
    ('最小点　s = 0', '20', '−25.4968', '39.9146', '65.41'),
    ('最小正间隙　s = 1', '20', '−26.5764', '42.9350', '69.51'),
], widths=[5.4, 1.6, 3.4, 3.2, 2.6], aligns=[L, C, C, C, C])
para('读法：散布从 0 走到 1，界 h(ν₁) 从 13.026 涨到 15.377（ν₁ 从 W 到 W+1，h 涨约 ln W 量级），左端只从 −37.672 跌到 −39.616。一涨一跌相加，余量反而多出 4.29；W = 20 那一档同理多出 4.10。', before=4)
para('即 (III.69) 的余量是 s 的增函数。而 (II.44) 的信息量也是 s 的增函数，两处朝同一方向放松，唯一的紧端在 s = 0——偏偏那里 (II.44) 空转（42 号 §3 的等号点）。')
para('另有一条：(III.70) 的左端在 a_t = s 时恒为 −kς，因为 Σν − kw − a* = (kW + s) − k(W + ς) − s = −kς，与散布无关。所以四处松量里，两处随 s 增（(II.44)、(III.69)），一处 s 无关（(III.70)），一处未核（(III.64)）。')

heading('6　判词')
para('(II.44) 的间隙极小点在 s = 1 的末端构型，值 1/k；(III.69) 的余量极小点在 s = 0。两点不是同一个点。')
para('所以 (M) 没有“最坏构型”：在 s = 0 处工具失效而阶乘侧最紧，在 s = 1 处工具最弱而阶乘侧最松。两端都试过了，两端都不足以判定 (M)。(M) 不是“某点最紧”型命题，它是“整段 s ∈ [0, 2W] 一致”型命题。')
para('造单一极端点这条路到此为止。剩下两条：给 s 全区间的一致估计，或走 35 号岔路③（认 κ = 2、接受 2/3 上限）。')

heading('7　订正')
para('一，上一轮报的 0.875 是散布为 1 时的上端，不是最小正间隙。真值 1/k = 0.125，构型 x = (1, …, 1, 0)。')
para('二，42 号表 1 第二行把 x = (1, 0, …, 0) 记作“最小非零 x”，是同一处错。该行应改为 x = (1, …, 1, 0)、间隙 0.1250、比值 0.125；同表其余三行不受影响。')
para('三，上一轮的隐含前提是“间隙最小 ⇒ (M) 最难”，表 2 直接否掉了它。间隙是工具的量，不是命题的量——这是 42 号 §7 那一类错的第四次，形状相同：把环节的一个读数当作整体的松紧。')

heading('8　证据')
para('_probe_M1_minspread.py：散布—间隙枚举（s = 1…3 的构型数与 min/max）、七构型表、两极端点的 (III.69) 精确值与 h(ν₁) 界；_probe_M1_gap.py：gap ≥ 0、取等判据与 AM–GM；41 号 §5：最小点 e 的形状与 H 的三因子闭式。')

doc.save(OUT)
print('saved', OUT)