# -*- coding: utf-8 -*-
"""生成 65 号 docx：43a1 的 h=2 trace 检验"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\65_43a1的h2_trace检验.docx'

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
r = p.add_run('65 号　43a1 的 h=2 trace 检验：类数机制正常，−19 与它无关')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('Δ = −20 的两个 Heegner 点之和落在 E(Q) 上，等于 −P；GZ 右边与 ĥ(P) 逐位相等')
set_run_font(r, cn='楷体', size=12)

para('一句话：Δ = −20 是 43a1 上第一个 h = 2 的判别式。两个 Heegner 点的 ψ 之和精确落在 E(Q) 上，'
     '等于 −P，GZ 右边与 ĥ(P) 在 40 位上相同。这说明 P_Δ 的类数结构没有问题，'
     '于是 64 号里 −19 的 2 倍不能用“重数”或“类数”解释——它只能是 −19 自己的局部现象。')

heading('1　为什么要测 h = 2')

para('上一轮拿到用户提供的引文核对，核心断言是“P_Δ 的重数等于类数，h(D)=1 时退化为 1”。'
     '这句话如果成立，就排除了“w/2 是重数”的读法，但也把 −19 的 2 倍推出去了：h(−19)=1，重数就是 1，'
     '翻不了倍。所以 −19 必须是别的东西。')

para('要验证这个推论，得先确认“重数 = 类数”这套机制本身在我们这条管线上是正常的。'
     'h = 1 的判别式只有一个点，测不出机制；h = 2 才有两个点可加，能看出 trace 是否落在 E(Q)。')

para('43a1 上第一个 h = 2 的分裂判别式是 Δ = −20。')

heading('2　两个点的构造')

para('Heegner 点的定义是 aτ² + bτ + c = 0，43 | a，b² − 4ac = −20，gcd(a,b,c) = 1。'
     '在 172 与 344 的模数下各有一个解：')

formula('a = 43，b = 18，c = 2：  τ₁ = (−18 + √−20)/86 = (−9 + √−5)/43')
formula('a = 86，b = 18，c = 1：  τ₂ = (−18 + √−20)/172 = (−9 + √−5)/86')

para('两个 τ 的关系是 τ₂ = τ₁/2，但它们不是同一个 Γ₀(43) 轨道，因为 h(−20) = 2。'
     '|q₁| = 0.72127445，|q₂| = 0.84927878，级数各取 8000 项。')

heading('3　两个 ψ 与它们的和')

caption('表 1　Δ = −20 的两个 ψ')
table([
    ['点', 'τ', '|q|', 'ψ(τ)'],
    ['τ₁', '(−9+√−5)/43', '0.7212744', '0.7657755259 − 0.5847367645 i'],
    ['τ₂', '(−9+√−5)/86', '0.8492788', '0.7657755259 + 0.5847367645 i'],
    ['τ₁+τ₂', '—', '—', '1.5315510519（虚部 2.6×10⁻³⁸）'],
], widths=[1.8, 4.0, 2.8, 8.0], aligns=[C, C, C, L], font=8.5)

para('两个 ψ 是精确的复共轭：实部逐位相同，虚部符号相反。和是实数，虚部只剩 10⁻³⁸ 的数值噪声。')

para('这个和模 Λ 之后落在 (0,−1)，也就是 −P。核对方式是和 z(−P) 的差：')

formula('(ψ₁ + ψ₂) − z(−P) = 0.0000000000 − 2.6×10⁻³⁸ i ∈ Λ')

para('还有一个更干净的巧合：ψ₁ + ψ₂ = 1.5315510519，而 64 号里 Δ = −7 的 ψ 是 −1.5315510519。'
     '两个数逐位相反。Δ = −7 的落点是 P，所以 −20 的 trace 落在 −P，与这个符号一致。'
     '这不是证明，但它说明两个判别式在 X₀(43) 上的点之间有真实的对应关系，不是数值噪声。')

heading('4　GZ 闭合')

caption('表 2　Δ = −20 的 GZ 检验')
table([
    ['量', '值'],
    ['√20·L(E,χ₋₂₀,1)', '5.452729672681734386'],
    ['GZ 右边', '0.062816507087487649'],
    ['ĥ(P)', '0.062816507087487649'],
    ['差', '3.2×10⁻⁵⁹'],
    ['比值', '1.0000000000'],
], widths=[6.0, 10.0], aligns=[L, C], font=9.0)

para('比值在 40 位上全是 1。注意这里 GZ 右边等于 ĥ(P)，不是 2ĥ(P)：'
     'h = 2 时两个点的高度之和仍然等于 ĥ(P)，所以单个点的 ĥ 是 ĥ(P)/2。'
     '这与 GZ 定理的写法一致——右边的归一化不随 h 变化。')

heading('5　K 的恒定性')

para('把 43a1 上跑过的判别式排在一起，√|Δ|·L(E,χ_Δ,1) 几乎全是同一个数：')

caption('表 3　43a1 上 √|Δ|·L 的值')
table([
    ['Δ', 'h', '√(|Δ|)·L', '倍数'],
    ['−3', '1', '5.452729672681734386', '1'],
    ['−7', '1', '5.452729672681734386', '1'],
    ['−8', '1', '5.452729672681734386', '1'],
    ['−20', '2', '5.452729672681734386', '1'],
    ['−19', '1', '21.81091869072693754', '4'],
], widths=[2.0, 2.0, 8.0, 3.0], aligns=[C, C, C, C])

para('四个判别式给同一个 K = 5.4527296726817344，只有 −19 是 4K。'
     'K 的恒定性在 61a1 上也出现过（−3、−4、−19 同一个 K），说明它是 split 判别式的普遍现象，'
     '不是 43a1 的巧合。−19 的 4 倍是唯一破例。')

heading('6　结论')

para('一、Δ = −20 的 trace 精确落在 E(Q) 上，等于 −P，虚部噪声 10⁻³⁸。')
para('二、GZ 右边与 ĥ(P) 在 40 位上相同，比值 1.0000000000。')
para('三、P_Δ 的类数结构正常：h = 2 给两点，和落有理点，没有多余因子。')
para('四、所以 −19 的 2 倍不能用重数或类数解释，它只能是 −19 自己的局部现象。')
para('五、K 的恒定性在 43a1 上被第四个判别式确认，−19 是唯一破例。')

para('把上一轮的话接上：用户给的引文说“重数 = 类数”，这条现在被 h = 2 的 trace 正面支持了。'
     '它排除了一个错误方向，但没有解释 −19。要解释 −19，得看 φ 在 τ_H(−19) 上为什么翻倍，'
     '而不是看 P_Δ 怎么数点。')

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(18)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('全文完')
set_run_font(r, cn='宋体', size=10.5)

doc.save(OUT)
print('saved', OUT)