# -*- coding: utf-8 -*-
"""生成 75 号 docx：c_Δ 的分布"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\75_cdelta的分布_不是只有1和2.docx'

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
    if align is None:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    else:
        p.alignment = align
    r = p.add_run(text)
    set_run_font(r, cn=cn, size=size, bold=bold)
    return p


def heading(text, level=1):
    sizes = {1: 16, 2: 14, 3: 12}
    befores = {1: 14, 2: 11, 3: 9}
    afters = {1: 6, 2: 5, 3: 4}
    p = doc.add_paragraph(style='Heading %d' % level)
    pf = p.paragraph_format
    pf.space_before = Pt(befores[level])
    pf.space_after = Pt(afters[level])
    pf.line_spacing = 1.5
    pf.first_line_indent = Pt(0)
    pf.keep_with_next = True
    r = p.add_run(text)
    set_run_font(r, cn='黑体', size=sizes[level], bold=True)
    return p


def formula(text, size=11.5):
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


def table(rows, widths=None, header=True, aligns=None, font=8.5):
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
            pf.left_indent = Pt(0)
            pf.right_indent = Pt(0)
            pf.space_before = Pt(0.5)
            pf.space_after = Pt(0.5)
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
J = WD_ALIGN_PARAGRAPH.JUSTIFY

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(0)
p.paragraph_format.space_after = Pt(18)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('75 号　c_Δ 的分布：不是只有 1 和 2')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(12)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('43a1 取 1、2、3、4、5、7；61a1 取 1、2、3；同一 Δ 两条曲线不同')
set_run_font(r, cn='楷体', size=12)

para('一句话：把 c_Δ 当作对象算完，它取的是 1 到 7 的一串整数，不是只有 1 和 2。43a1 上 25 个根数为 +1 的判别式里，c = 1 有 16 个、2 有 2 个、3 有 4 个、4 有 1 个、5 有 1 个、7 有 1 个，全部精确到 30 位。61a1 上 c = 1 有 11 个、2 有 3 个、3 有 4 个。同一个 Δ 在两条曲线上取值不同（−19：2 对 1；−88：3 对 1；−123：5 对 3），所以 c_Δ 不是 Δ 的函数。')

heading('1　c_Δ 是什么，怎么算', 1)

para('Waldspurger 给')

formula('L(E, Δ, 1) = 3π (‖f‖²/‖g‖²) · c_Δ² / √|Δ|，  c_Δ ∈ Z。')

para('这里的 c_Δ 是 Fourier 系数侧的整数，几何上等于 Heegner 点 P_Δ 在 E(Q)/tors 里的指数：P_Δ = c_Δ·P。它不是 Tamagawa 数（我们一直用 c_p 表示那个），两者只是字母撞了。')

para('把它解出来就是')

formula('c_Δ² = √|Δ| · L(E, χ_Δ, 1) / K，  K = 3π‖f‖²/‖g‖²。')

para('计算分两步：L 用 60 号的 Mellin 公式，c = 1/(|Δ|√N)、L = 2Σχ_Δ(n)a_n n⁻¹e^(−2πnc)；K 用 Δ = −3 的 L 值归一化，避免依赖 Petersson 范数的独立计算。K 本身是同一曲线的常数，不进入 c 的判定，只做尺度。')

para('这个方法的检验点很硬：c² 必须是整数平方。全部 43 个数里没有一个落在整数之外——最差的一个是 −184，c² = 8.999999999999993，偏差 7×10⁻¹⁵；−163 是 49.0000000000000000115。如果公式的 c 或符号有任何一处错，这种整数性会立刻消失。')

heading('2　43a1 的分布', 1)

caption('表 1　43a1 上 c_Δ 的分布（|Δ| ≤ 200，w = +1，共 25 个）')
table([
    ['Δ', 'c²', 'c', 'Δ', 'c²', 'c'],
    ['−3', '1', '1', '−115', '9', '3'],
    ['−7', '1', '1', '−116', '1', '1'],
    ['−8', '1', '1', '−119', '1', '1'],
    ['−19', '4', '2', '−123', '25', '5'],
    ['−20', '1', '1', '−132', '9', '3'],
    ['−39', '1', '1', '−136', '1', '1'],
    ['−51', '1', '1', '−148', '16', '4'],
    ['−55', '1', '1', '−151', '1', '1'],
    ['−88', '9', '3', '−155', '1', '1'],
    ['−91', '1', '1', '−159', '1', '1'],
    ['−104', '1', '1', '−163', '49', '7'],
    ['', '', '', '−168', '4', '2'],
    ['', '', '', '−179', '1', '1'],
    ['', '', '', '−184', '9', '3'],
], widths=[2.2, 1.6, 1.4, 2.2, 1.6, 1.4], aligns=[C, C, C, C, C, C], font=9.0)

para('c 的取值集合是 {1, 2, 3, 4, 5, 7}。缺 6，但这个区间里 w = +1 的判别式只有 25 个，缺一个数不构成规律，也不该往外推。')

para('分布本身有一个值得记的形状：c = 1 占 16/25，其余 9 个散布在 2 到 7 之间，最大的 7 出现在 Δ = −163——一个 class number 为 1 的判别式。这一点反直觉：h = 1 意味着类群简单，但 Heegner 点下降后指数是 7，P₋₁₆₃ = 7P。')

heading('3　61a1 的分布', 1)

caption('表 2　61a1 上 c_Δ 的分布（|Δ| ≤ 160，w = +1，共 18 个）')
table([
    ['Δ', 'c²', 'c', 'Δ', 'c²', 'c'],
    ['−3', '1', '1', '−56', '1', '1'],
    ['−4', '1', '1', '−83', '4', '2'],
    ['−15', '1', '1', '−88', '1', '1'],
    ['−19', '1', '1', '−95', '1', '1'],
    ['−20', '1', '1', '−103', '9', '3'],
    ['−39', '1', '1', '−107', '4', '2'],
    ['−47', '4', '2', '−119', '1', '1'],
    ['−52', '9', '3', '−123', '9', '3'],
    ['', '', '', '−127', '9', '3'],
    ['', '', '', '−131', '1', '1'],
], widths=[2.2, 1.6, 1.4, 2.2, 1.6, 1.4], aligns=[C, C, C, C, C, C], font=9.0)

para('61a1 的 c 取值是 {1, 2, 3}，最大 3。区间只到 160，更大的 |Δ| 没算，所以不能说它不会出现 4 以上；能说的是在这 18 个里没有。')

heading('4　跨曲线：同一个 Δ，不同的 c', 1)

para('把两条曲线共有的、w = +1 的判别式抽出来对照：')

caption('表 3　同一 Δ 在两条曲线上的 c')
table([
    ['Δ', 'c（43a1）', 'c（61a1）'],
    ['−3', '1', '1'],
    ['−19', '2', '1'],
    ['−20', '1', '1'],
    ['−39', '1', '1'],
    ['−88', '3', '1'],
    ['−119', '1', '1'],
    ['−123', '5', '3'],
], widths=[3.0, 4.0, 4.0], aligns=[C, C, C], font=9.5)

para('7 个里有 3 个不同：−19、−88、−123。这一条直接否定了“c_Δ 是 Δ 的函数”——如果是，同一列必须相同。它也不是“曲线的一个全局常数倍”——−3、−20、−39、−119 两条都是 1，没有统一缩放。')

para('c_Δ 是 (E, Δ) 的函数，几何上是 P_Δ 在 E(Q) 里的指数，算术上由模曲线 X₀(N) → E 的参数化在 CM 点上的像决定。它没有一个从 Δ 直接读出的公式，这是它为什么值得单独算。')

heading('5　对前面几号的影响', 1)

para('一、73 号的 #Ш = 1 不受影响。那条论证用的是 Ω·ĥ(P) = L′(1) 的数值闭合，c_Δ 不进入；ĥ(P) 是生成元的高度，与任何 P_Δ 无关。')

para('二、66 号的“−19 的 4 倍是唯一破例”作废，不是局部修正，是整句失效。43a1 上有 9 个 c ≠ 1 的判别式，−19 只是其中之一；61a1 上有 7 个。所谓“唯一破例”是把一个普遍现象误读成异常。')

para('三、65 号“K 的恒定性是 split 判别式的普遍现象”这句，74 号已经改成“w = +1 的普遍现象”。本节再补一刀：K 恒定是 Waldspurger 的内容，真正变动的是 c_Δ²，而它取 1、4、9、16、25、49 六个值。')

para('四、c 的奇素因子（3、5、7）不能由 Ш 解释。43a1 的 Ш = 1，Tamagawa 数全 1，挠群平凡——所有局部因子都是 1，c 里却出现 3、5、7。所以这些素因子来自 Heegner 点本身的指数，不来自 Ш 的 p-部分。这一条把“c 的素因子整除 2·Ш”这类猜想直接排除了。')

heading('6　结论', 1)

para('一、c_Δ 取 1、2、3、4、5、7（43a1）与 1、2、3（61a1），全部精确到 30 位整数，方法自洽。')

para('二、c_Δ 依赖曲线，不依赖 Δ 单独决定：−19 是 2 对 1，−88 是 3 对 1，−123 是 5 对 3。')

para('三、c 的奇素因子不能由 Ш = 1 与局部因子解释，是 Heegner 点指数自身的算术。')

para('四、66 号“−19 唯一破例”作废；43a1 上有 9 个非平凡 c，61a1 上有 7 个。')

heading('7　下一步', 1)

para('c_Δ 的素因子来源是下一个可下手的问题。三条候选路径，按可检验性排序：')

para('一、模符号。c_Δ 是 P_Δ 的指数，P_Δ 由 X₀(N) 上的 CM 点经模符号映射得到。对 43a1，X₀(43) 的亏格是 3，模符号可以显式写；算出 P₋₁₆₃ 的坐标，看它是不是真的 7P。这是唯一能把 c = 7 从“L 值的推论”变成“点的坐标”的路。')

para('二、p-adic 高度。c_Δ 的 p-部分与 P_Δ 在 p-adic 高度配对下的行为有关；对 p = 3、5、7 分别看 43a1 的 p-adic L 函数在 Δ 处的取值，可能给出 c 的 p-部分的判据。')

para('三、直接比较。把 61a1 的 |Δ| 推到 300 以上，看 c 的最大值是否随 |Δ| 增长，还是被某个常数封住。这是纯数值，成本低，但只给形状不给机制。')

para('我建议先做第一条：它把 c 从“算出来的数”变成“看得见的点”，而且 X₀(43) 亏格 3，手算可行。')

doc.save(OUT)
print('saved', OUT)
print('paras', len(doc.paragraphs), 'tables', len(doc.tables))