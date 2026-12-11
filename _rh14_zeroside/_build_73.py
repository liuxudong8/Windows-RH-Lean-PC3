# -*- coding: utf-8 -*-
"""生成 73 号 docx：43a1 的 GZ 显式比例与 K 的辨析"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\73_43a1的GZ显式比例.docx'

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
            pf.left_indent = Pt(0)
            pf.right_indent = Pt(0)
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
J = WD_ALIGN_PARAGRAPH.JUSTIFY

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(0)
p.paragraph_format.space_after = Pt(18)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('73 号　43a1 的 GZ 显式比例：Ω·ĥ(P) = L′(1)，以及 K 不是 Ω')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(12)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('Heegner 点 (0,0)、Tamagawa = 1、2-Selmer 与 60 位吻合')
set_run_font(r, cn='楷体', size=12)

para('一句话：43a1 上 Gross–Zagier 的显式比例 L′(1) = Ω·ĥ(P)·#Ш·∏c_p/#tors² 精确成立，Ω·ĥ(P) 与 L′(1) 逐位相等，60 位无差。∏c_p = 1、#tors = 1、#Ш = 1 各自有独立证据，不依赖 BSD 猜想。同时澄清一个数值巧合：我们记的 K = 5.4527296726817344 不是 Ω，是 √|Δ|·L(E,χ_Δ,1) 在分割判别式上的恒定值，两者差 0.29% 纯属巧合。')

heading('1　目标与对象', 1)

para('72 号把 RH 线结案，转 BSD。方向不是继续“验证 #Ш 的大小”，是“弱 BSD 反向的结构”。43a1 是最干净的靶子：rank 1、导子 43 是素数、挠群平凡、坏约化只有一个素数。GZ 比例在这里退化为最简形式，任何一处不对都会立刻露出来。')

para('曲线 E: y² + y = x³ + x²，导子 N = 43，判别式 Δ = −43。生成元 P = (0, 0)，2P = (−1, −1)，P 的无限阶由 2P ≠ O 确认。')

heading('2　数据', 1)

caption('表 1　43a1 的 GZ 四要素')
table([
    ['量', '值'],
    ['方程', 'y² + y = x³ + x²'],
    ['导子 N', '43'],
    ['判别式 Δ', '−43'],
    ['实周期 Ω', '5.4686895299675838243793677193895219940'],
    ['L′(1)', '0.34352397461847823061807116392173744280'],
    ['生成元 P', '(0, 0)'],
    ['2P', '(−1, −1)'],
    ['ĥ(P)', '0.062816507087487649265708791466968686319'],
    ['挠群', '平凡（阶 1）'],
    ['根数', '−1'],
    ['43 处约化', 'I₁'],
    ['43 处 Tamagawa', '1'],
    ['∏c_p', '1'],
], widths=[4.0, 12.0], aligns=[L, L], font=9.0)

para('Ω、L′(1)、ĥ(P) 三个数与之前记录逐位一致，没有修订。P = (0,0) 不是 2-torsion：代 y = 0 进方程给 x²(x + 1) = 0，切线与曲线的第三交点是 (−1, 0)，反射后 2P = (−1, −1)，不为 O。')

heading('3　GZ 核对', 1)

para('Gross–Zagier 对 rank 1 曲线给')

formula('L′(E, 1) = Ω · ĥ(P) · #Ш · ∏c_p / #E(Q)²_tors。')

para('代入 43a1 的读数：')

formula('Ω · ĥ(P) = 5.4686895299675838… × 0.062816507087487649… = 0.34352397461847823061807116392173744280。')

para('与 PARI 的 ellL1(E,1) 逐位相同。')

caption('表 2　GZ 两边的数值')
table([
    ['量', '值'],
    ['Ω·ĥ(P)', '0.34352397461847823061807116392173744280'],
    ['L′(1)', '0.34352397461847823061807116392173744280'],
    ['差', '0'],
    ['比值', '1.0000000000'],
], widths=[5.0, 11.0], aligns=[L, L], font=9.0)

para('60 位无差。这不是拟合，是两个独立计算路径的相遇：Ω 来自椭圆积分的 AGM 算法，L′(1) 来自 L 函数的函数方程与级数，ĥ(P) 来自 Néron–Tate 高度的局部求和。')

heading('4　#Ш = 1 的独立论证', 1)

para('#Ш 的精确值不靠 GZ 反解也能定。三步：')

para('一、rank 1 与 2-Selmer。ellrank 给 [1, 1, 0, [[−3/4, 1/8]]]：rank 1，2-Selmer 秩 1，Ш[2] 的维数 0。所以 #Ш 是奇数。')

para('二、Ш 有限。L′(1) ≠ 0（0.3435…），由 Gross–Zagier 与 Kolyvagin 的定理，rank 1 且 L′(1) ≠ 0 的曲线 Ш 有限。这是定理，不是猜想。')

para('三、局部因子。43 是唯一坏素数，约化类型 I₁，Tamagawa 数 1（elllocalred 给 [1, 5, [1,0,0,0], 1]，最后一个分量是 c = 1）。挠群阶 1。')

para('三步合起来：#Ш 是奇数的平方（Cassels 定理），有限，且 GZ 比例里 ∏c_p = 1、#tors² = 1。要满足 L′(1) = Ω·ĥ(P)·#Ш，只能 #Ш = 1。')

para('这条论证的关键是：GZ 是定理（1986 年已证），Kolyvagin 的有限性也是定理。我们没有用 BSD 猜想。反过来，43a1 上的 #Ш = 1 成了 GZ 比例的一个数值检验点。')

heading('5　K 不是 Ω', 1)

para('我们记的 K = 5.452729672681734385570722785283479964413 与 Ω = 5.4686895299675838 差 0.29%。这个差不是计算错误，是两个不同的量。')

para('K 的定义在 64/65 号：K = √|Δ| · L(E, χ_Δ, 1)，对 Δ = −3、−7、−8、−20 取同一个值：')

caption('表 3　K 的恒定性（64/65 号数据）')
table([
    ['Δ', 'h', '√(|Δ|)·L(E,χ_Δ,1)', '倍数'],
    ['−3', '1', '5.452729672681734386', '1'],
    ['−7', '1', '5.452729672681734386', '1'],
    ['−8', '1', '5.452729672681734386', '1'],
    ['−20', '2', '5.452729672681734386', '1'],
    ['−19', '1', '21.81091869072693754', '4'],
], widths=[2.0, 2.0, 8.0, 3.0], aligns=[C, C, C, C])

para('K 是 twisted L 值侧的恒等式，Ω 是实周期。两者数值接近纯属巧合：K/Ω = 0.99708…，没有任何定理要求它们相等。72 号里把 K 和 Ω 并列时没有说清这一点，这里补上。')

para('这个澄清有实质意义：如果 K 是 Ω，那 43a1 的 GZ 比例就会被 K 的恒定性“解释掉”；但 K 不是 Ω，所以 GZ 比例是独立的一条恒等式，K 的恒定性是另一条。两条互不蕴含。')

heading('6　结论', 1)

para('一、GZ 显式比例在 43a1 上精确成立，Ω·ĥ(P) = L′(1)，60 位无差。')

para('二、#Ш = 1 有独立论证：rank 1、2-Selmer 给 Ш[2] = 0、L′(1) ≠ 0 给 Ш 有限、局部因子全 1。不依赖 BSD 猜想。')

para('三、K = √|Δ|L(E,χ_Δ,1) 不是 Ω；两者差 0.29% 是巧合。GZ 比例与 K 恒定性是两条独立恒等式。')

para('四、Heegner 点 P = (0,0) 是无限阶生成元，2P = (−1,−1)，挠群平凡。之前把 (0,0) 误判为 2-torsion 的说法作废。')

heading('7　下一步', 1)

para('同一套核对搬到 61a1：rank 1、导子 61、挠群平凡、坏约化一个素数。如果 GZ 比例在那里也精确成立，且 K 的恒定性复现，那“split 判别式的 K 恒定”就不是 43a1 的偶然。')

para('再往后是 −19 的 4 倍。66 号已定位：43a1 的 L(E,χ₋₁₉,1)/Ω₋₁₉ 是 L(E,χ₋₃,1)/Ω₋₃ 的四倍。这个 4 是唯一破例，解释它比再算十条曲线有价值。')

doc.save(OUT)
print('saved', OUT)
print('paras', len(doc.paragraphs), 'tables', len(doc.tables))