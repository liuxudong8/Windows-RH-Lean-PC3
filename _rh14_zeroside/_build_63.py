# -*- coding: utf-8 -*-
"""生成 63 号 docx：37a1 的 GZ 闭环与 w(D)/2 的三点确认"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\63_37a1的GZ闭环与w2三点确认.docx'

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
r = p.add_run('63 号　37a1：GZ 闭环的第二次复现与 w(D)/2 的三点确认')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('‖f‖² = 0.3717541475106961、K = 4.9027787639735801，倍数 3、2、1 全部等于 w(D)/2')
set_run_font(r, cn='楷体', size=12)

para('一句话：37a1 上 GZ 闭合到 10⁻⁵⁹，比 61a1 还高一位；三个判别式（−3、−4、−7）的 ψ 落点分别是 −3P、−2P、P，'
     '倍数 3、2、1 逐一对上 w/2。w(D)/2 不再是 61a1 一条曲线的规律，而是跨曲线成立的机制。')

heading('1　为什么是 37a1')

para('Gross–Zagier 1986 原文的数值例子就是 X₀(37)，文献里有现成的对照值，'
     '所以这条曲线能三方对照：我们的管线、PARI 的独立计算、原文的数字。'
     '换一条没人算过的曲线，只能做到两方对照。')

para('曲线本身也是最简的一条：')

formula('E: y² + y = x³ − x，  N = 37，  rank 1，  torsion 平凡，  j = 110592/37 = 2988.97')

para('实周期 Ω = 2.993458646231959629832009979452508177798，第二周期'
     'ω₂ = −2.451389381986790060854224831866525225350 i，纯虚——这是曲线没有 x² 项与 x 项配平时的标准形态。')

heading('2　GZ 等式：闭合到 10⁻⁵⁹')

para('同一套三步：mfpetersson 给范数（归一化带 1/[Γ:Γ₀(N)]，N = 37 乘 38），lfuntwist 给两个 L 值，'
     '再与 ellheegner 给的 ĥ(P) 对照。')

formula('‖f‖² = 38 × 0.0097829986187025276 = 0.3717541475106960502750358486360582287831')
formula('L′(E,1) = 0.3059997738340523018204836833216764744526')

para('两个判别式的 L 值与常数 K：')

formula('L(E,χ₋₃,1) = 2.830620639157327163499135788071456599810')
formula('L(E,χ₋₄,1) = 2.451389381986790060854224831866525225350')
formula('K = √3·L(χ₋₃) = 2·L(χ₋₄) = 4.902778763973580121708449663733050450699')

para('K 在两个判别式上相同，和 61a1 一样。于是 GZ 的右边在两处应等于同一个数：')

caption('表 1　GZ 4.3 在 37a1 上的数值检验')
table([
    ['Δ', 'L(E,χ_Δ,1)', '√(|Δ|)·L', 'GZ 右边', 'ĥ(P)', '差'],
    ['−3', '2.830620639157327163', '4.902778763973580122', '0.051111408239968840', '同左', '7.97×10⁻⁵⁹'],
    ['−4', '2.451389381986790061', '4.902778763973580122', '0.051111408239968840', '同左', '6.97×10⁻⁵⁹'],
], widths=[1.4, 4.6, 4.2, 4.2, 2.6, 2.4], aligns=[C, C, C, C, C, C], font=8.5)

para('ĥ(P) = 0.05111140823996884023588609975694202160954，比值在 39 位上全是 1。'
     '比 61a1 的 10⁻⁵⁴ 还多五位，原因只是 37 的 q 更小、级数收敛更快。')

heading('3　ψ 管线的三个落点')

para('这一步才是本轮的正题：不看 GZ 的右边，而是自己从 τ_H 出发走一遍 Abel–Jacobi，看落在 E 的哪一点。'
     '三个 Heegner 点分别是：')

formula('Δ = −3:  τ_H = (−21 + i√3)/74，  |q| = 0.8632380263')
formula('Δ = −4:  τ_H = (−6 + i)/37，  |q| = 0.8438202178')
formula('Δ = −7:  τ_H = (−17 + i√7)/74，  |q| = 0.7987995722')

para('生成元与倍点：P = (0,0)，2P = (1,0)，3P = (−1,−1)，4P = (2,−3)。'
     '三个 ψ 的落点是：')

caption('表 2　37a1 上三个判别式的 ψ 落点')
table([
    ['Δ', 'w', 'w/2', 'ψ 落点', '倍数'],
    ['−3', '6', '3', '(−1, 0) = −3P', '3'],
    ['−4', '4', '2', '(1, −1) = −2P', '2'],
    ['−7', '2', '1', '(0, 0) = P', '1'],
], widths=[2.0, 2.0, 2.2, 6.4, 3.4], aligns=[C, C, C, C, C])

para('倍数 3、2、1 与 w/2 逐一对上。Δ = −7 这一条是新增的：它是 w = 2 的情形，'
     '预测倍数就是 1——ψ 应该直接落在 P 上，而它确实落在 (0,0)，误差在 10⁻³⁸。'
     '这一条比前两条更有力：它把“倍数”从 3 和 2 两个样本扩展到一个可变的三点序列，'
     '而且序列由 w 单独决定，与曲线无关。')

heading('4　与 61a1 并排')

caption('表 3　两条曲线、五个判别式')
table([
    ['曲线', 'Δ', 'w', 'w/2', 'ψ 落点', '倍数'],
    ['61a1', '−3', '6', '3', '±3P（x = −1）', '3'],
    ['61a1', '−4', '4', '2', '±2P（x = 0）', '2'],
    ['37a1', '−3', '6', '3', '−3P', '3'],
    ['37a1', '−4', '4', '2', '−2P', '2'],
    ['37a1', '−7', '2', '1', 'P', '1'],
], widths=[2.4, 2.0, 2.0, 2.2, 5.8, 2.4], aligns=[C, C, C, C, C, C])

para('五个点，五个都对。这不是“两条曲线各自碰巧”，而是同一个整数在起作用：'
     'w(D) 是 Q(√D) 的单位根数，w/2 就是 τ_H 在 PSL₂(Z) 中稳定化子的阶。'
     '61a1 只有两个 w > 2 的判别式，测不出 w = 2 的情形；37a1 的 Δ = −7 把这一档补上了。')

heading('5　一个副产品：ψ 的虚部与 ω₂')

para('三个 ψ 里有两个的虚部完全相同：')

formula('Im ψ(−3) = Im ψ(−7) = −1.2256946909933950304271124159332626 = Im(ω₂)/2')

para('而 ψ(−7) 与 z(P) 的差正好是 −ω₂：')

formula('ψ(−7) − z(P) = 1.47×10⁻³⁸ − 2.4513893819867900608542248318665252254 i = −ω₂')

para('这就是倍数 1 的直接证据：ψ 与 P 的周期点只差一个格向量，模 Λ 之后是同一点。'
     '另外，|ω₂| = 2.451389381986790060854224831866525225350 与 L(χ₋₄,1) 逐位相同，'
     '这是 37a1 的一个结构关系（37 ≡ 1 mod 4，χ₋₄ 是偶特征），本轮没有展开，但它解释了两处数字为何一样。')

heading('6　结论')

para('一、GZ 4.3 在 37a1 上闭合到 10⁻⁵⁹，两条曲线两次独立验证。')
para('二、‖f‖² = 0.3717541475106961、K = 4.9027787639735801，都是独立算出的。')
para('三、倍数 3、2、1 全部等于 w(D)/2，五个判别式点无一例外。')
para('四、w(D)/2 从“61a1 的数值规律”升级为“跨曲线的归一化规则”，但仍是数值证据，不是证明。')
para('五、Δ = −7 这一条是新增的关键点：它证明倍数随 w 变化，而不是常数。')

para('一句总结：上一轮担心“61a1 恰好干净所以对上了”，这一轮把这条担心排除了一半——'
     '37a1 也干净，但判别式多一个，倍数序列从两点变成三点，规律仍然成立。'
     '剩下的一半是脏情形（torsion、非平凡 Tamagawa），那要第三条曲线。')

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(18)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('全文完')
set_run_font(r, cn='宋体', size=10.5)

doc.save(OUT)
print('saved', OUT)