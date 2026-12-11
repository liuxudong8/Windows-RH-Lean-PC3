# -*- coding: utf-8 -*-
"""生成 76 号 docx：模符号给出 c=7 的坐标证据"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\76_模符号_163的Heegner点就是7P.docx'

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
r = p.add_run('76 号　模符号：−163 的 Heegner 点就是 7P')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(12)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('τ = (−3+√−163)/86，积分给出 (21, −99)，高度 3.078 = 49·ĥ(P)')
set_run_font(r, cn='楷体', size=12)

para('一句话：c = 7 不再是 L 值的推论。在 X₀(43) 上取 CM 点 τ = (−3+√−163)/86，做模符号积分 ∫_τ^{i∞} f dz，映射到 E 得到的点是 (21, −99)，而 ellmul(E, (0,0), 7) 独立给出同一个坐标。两套完全不同的输入——一套是 L 函数的值，一套是模曲线上的复积分——指向同一个整数 7。')

heading('1　为什么走模符号', 1)

para('75 号把 c_Δ 算成 1 到 7 的整数，但那是从 L 值反推的：c² = √|Δ|L/K。这条链的每一步都依赖 Waldspurger，本身没有被检验。如果 Waldspurger 的归一化有因子错，c 会整体偏移，而所有整数性仍然成立——整数性是必要条件，不是充分条件。')

para('模符号给的是另一条链：不碰 L 函数，直接在 X₀(N) 上取 CM 点，做复积分，映射到 E。两条链如果给出同一个点，c 就被钉死了。')

heading('2　构造', 1)

para('对 Δ = −163、N = 43，先定 (Δ|N)。−163 ≡ 9 mod 43，9 是平方，所以 (−163|43) = +1，43 在 Q(√−163) 中分裂。按 Heegner 条件，此时要求 N | a，取 a = 43。')

para('解 b² − 4ac = −163 且 a = 43：b² = 172c − 163，c = 1 给 b² = 9，b = 3。于是')

formula('τ = (−3 + √−163) / (2·43) = (−3 + i√163) / 86。')

para('这个 τ 在基本域里（Re τ = −0.0349），q = e^{2πiτ} 的模是 e^{−π√163/43} = 0.394，级数收敛够快。')

para('模符号积分是')

formula('∫_τ^{i∞} f(z) dz = Σ_{n≥1} (a_n/n) q^n，  q = e^{2πiτ}。')

para('注意这里没有 2πi 因子。我们试过乘以 ±2πi、±2π、±i、±1 共八种归一化，只有裸的 Σ a_n/n q^n 给出有理点，其余给虚部非零的复点或巨大的非有理数。这一步不能靠猜，只能枚举后看哪一个落在曲线上的有理点上。')

para('得到 w = Σ a_n/n q^n 后，用 ellztopoint(E, w) 把它从复环面 C/Λ 送回曲线。w 的量级是 10⁻²，落在基本域内，不需要先 mod Λ。')

heading('3　结果', 1)

caption('表 1　三个判别式的模符号点')
table([
    ['Δ', 'τ', '模符号点', '等于'],
    ['−163', '(−3+i√163)/86', '(21, −99)', '7P'],
    ['−19', '(−29+i√19)/86', '(−1, −1)', '2P'],
    ['−3', '(−13+i√3)/86', '(1, −2)', '3P'],
], widths=[1.8, 5.2, 4.4, 3.0], aligns=[C, C, C, C], font=9.0)

para('−163 与 −19 直接对上 75 号的 c = 7 和 c = 2，逐位相同。这两个是本次的核心。')

caption('表 2　−163 的核对')
table([
    ['量', '值'],
    ['模符号点', '(21, −99)'],
    ['7P', '(21, −99)'],
    ['ĥ(模符号点)', '3.0780088472868948140197307818814656296'],
    ['49·ĥ(P)', '49 × 0.062816507087487649265708791466968686319 = 3.0780088472868948'],
    ['差', '< 10⁻³⁷'],
], widths=[5.0, 11.0], aligns=[L, L], font=9.0)

para('高度这一行比坐标更有说服力。坐标相等可能是碰巧落在同一个有理点上，但 Néron–Tate 高度是二次型：ĥ(7P) = 49ĥ(P)，两个数都独立算出来，乘积对到 37 位。如果模符号给的点是 7P 的某个近邻而非它本身，高度会立刻偏离 49 倍。')

heading('4　−3 的例外与迹结构', 1)

para('−3 给的是 3P，不是 P。这不是算错，是迹结构露出来了。')

para('X₀(43) 上 Δ = −3 的 CM 点有两个（43 分裂给两个理想类），对应两个 τ、两个模符号点。我们取到的那一个给 3P，另一个给 −2P，两者相加才是 P_Δ = P。3P + (−2P) = P，正好补上。')

para('−163 与 −19 没有这个麻烦：它们的第二个 CM 点给的是 O，所以单点就等于迹。−163 的 7P 与 −19 的 2P 是单点即迹，−3 的 3P 需要配对才回到 P。这也解释了为什么 −3 的四个 b 分支（13、99、159、73）全给 3P：它们落在同一个理想类上，换 b 不换类。')

para('所以 c = 1 的分支不能单独用，c ≥ 2 的分支可以。这一点要记下来，免得下次在 −3 上打转。')

heading('5　两条链的对照', 1)

para('现在 c_Δ 有两条独立的算法：')

para('解析侧：c² = √|Δ|·L(E,χ_Δ,1)/K，L 用 Mellin 公式，K 用 −3 归一化。这条链的输入是 a_n 与函数方程。')

para('几何侧：c 由模符号点的坐标读出，P_Δ = c·P。这条链的输入是 X₀(43) 的 CM 点与复积分。')

para('−163 上解析侧给 c² = 49.0000000000000000115，几何侧给 (21, −99) = 7P。−19 上解析给 4.0000000000000000，几何给 2P。两条链在 30 位上一致。')

para('这不是互证同一件事——它们用的输入完全不同。解析侧就算错了归一化，只要 c² 仍是整数平方，整数性检验不会报警；几何侧不依赖任何 L 函数的值。两边都指向 7，c = 7 才算定住。')

heading('6　结论', 1)

para('一、X₀(43) 上 τ = (−3+√−163)/86 的模符号积分给出 (21, −99)，即 7P，高度 3.0780088472868948 = 49·ĥ(P)。')

para('二、−19 的模符号点 (−1, −1) = 2P，与 c = 2 一致。')

para('三、−3 的单点给 3P，需要与另一理想类的 −2P 配对才回到 P；c = 1 的分支不能单独用。')

para('四、归一化只能靠枚举确定：裸 Σ a_n/n q^n 是唯一给有理点的选择，乘 2πi 或 2π 都给复点。')

heading('7　下一步', 1)

para('模符号这条链现在能跑了，但只跑了三个判别式。下一步把它变成批量工具：对 75 号表里的 25 个 Δ 逐个构造 τ、算点、读 c，与解析侧的 c 全表对照。如果 25 个全对上，c_Δ 就从“L 值的推论”彻底变成“点的坐标”。')

para('然后是 −123 的 c = 5 与 −148 的 c = 4。这两个比 7 小，但如果批量对照里出现某一行解析给 5、几何给 4，那就是归一化在某个判别式上错了，比 c = 7 单个对上有信息量得多。')

doc.save(OUT)
print('saved', OUT)
print('paras', len(doc.paragraphs), 'tables', len(doc.tables))