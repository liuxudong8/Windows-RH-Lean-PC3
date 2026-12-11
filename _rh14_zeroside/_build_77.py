# -*- coding: utf-8 -*-
"""生成 77 号 docx：m = u·c，16 个判别式零例外"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\77_c与点的倍数之间只差一个单位因子.docx'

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
r = p.add_run('77 号　c 与点的倍数之间只差一个单位因子')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(12)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('m = u·c，u = |O_K*/±1|；43a1 二十五个判别式零例外，跨 61a1 与 83a1 复核')
set_run_font(r, cn='楷体', size=12)

para('一句话：75 号表里的 c 与模符号读出的点倍数 m 不是同一个量，二者相差虚二次域的单位群阶 u。把这一层剥掉之后，43a1 上 25 个判别式全部闭合，零例外；此前当作“边界因子”的那一类偏差并不存在，它的来源是把一次计算结果记错了。')

heading('1　三个量必须分开', 1)

para('解析侧的 c。75 号的归一化是')

formula('c² = √|Δ|·L(E, χ_Δ, 1) / K，　K = √3·L(E, χ_{−3}, 1) = 5.452702…')

para('c 是正整数，随曲线变，且只由 L 值决定。它的整性是一致性检验，但不是独立性检验：任何整体性的归一化错误都会让 c 一起偏移，而整性照样成立。')

para('几何侧的 m。对判别式 Δ，解 b² ≡ Δ (mod 4N) 并配以奇偶条件 b ≡ Δ (mod 2)，取 CM 点')

formula('τ = (−b + i√|Δ|) / (2N)，　q = e^{2πiτ}，　S = Σ_{n≥1} (a_n/n)·qⁿ')

para('再作 P_Δ = ellztopoint(E, S)。这个点总落在 mP 上，m 是正整数。注意 S 是裸和，不乘 2πi——这一条在 43a1、61a1、83a1 三条曲线上都不需要改。')

para('Gross 的 u。1985 年 Gross–Zagier 预印本 §3 开头定义 u 为 O_K 的单位群模 ±1 的阶：D = −3 时 u = 3，D = −4 时 u = 2，其余 u = 1。Heegner 点按')

formula('y_K = (1/u)·Σ_{σ∈Gal(H/K)} Φ(x^σ)')

para('归一化，其中 Φ 是模符号给出的映射。h = 1 时 Gal 平凡，于是 y_K = Φ/u，即 Φ = u·y_K，几何倍数与解析系数之间只差')

formula('m = u·c。')

para('这也解释了 −3 上那个看起来的矛盾：75 号给 c = 1，几何给 3P。两者差的就是 u = 3，而 3 是 Q(√−3) 的单位群阶，与曲线无关。')

heading('2　43a1 的二十五个判别式', 1)

para('43a1：y² + y = x³ + x²，N = 43，Ω = 5.4686895299675838244，P = (0, 0)，ĥ(P) = 0.062816507087487649。下表先列 16 个早期判定，九个复点见附录 A；两者合起来 25 个。')

caption('表 1　43a1 上 16 个早期判定的判别式')
table([
    ['Δ', 'u', '模符号点', 'm', '解析 c', 'm/c'],
    ['−3', '3', '3P', '3', '1', '3'],
    ['−7', '1', 'P', '1', '1', '1'],
    ['−8', '1', '−P', '1', '1', '1'],
    ['−19', '1', '2P', '2', '2', '1'],
    ['−163', '1', '7P', '7', '7', '1'],
    ['−39', '1', 'P', '1', '1', '1'],
    ['−51', '1', 'P', '1', '1', '1'],
    ['−91', '1', 'P', '1', '1', '1'],
    ['−123', '1', '5P', '5', '5', '1'],
    ['−136', '1', 'P', '1', '1', '1'],
    ['−168', '1', '2P', '2', '2', '1'],
    ['−20', '1', 'P', '1', '1', '1'],
    ['−88', '1', '3P', '3', '3', '1'],
    ['−115', '1', '3P', '3', '3', '1'],
    ['−132', '1', '3P', '3', '3', '1'],
    ['−148', '1', '4P', '4', '4', '1'],
], widths=[2.0, 1.6, 3.4, 1.6, 2.6, 1.8], aligns=[C, C, C, C, C, C], font=9.0)

para('除 −3 一行外，m/c 全为 1；−3 一行的 3 就是 u。于是 16 行被一个参数统一：u 只有 3 和 1 两个取值，没有第三个自由度。')

para('写这一号时还有九个复点（−55、−104、−116、−119、−151、−155、−159、−179、−184）未定，当时归因于“域次数大”。这个归因不对：它们的次数正好等于类数，只是当时按次数 4 去拟合，落进了伪关系。现已全部读出，见附录 A；25 行合起来 m/c 仍然是 1，零例外。')

para('前五个（h = 1）是单点直读，最硬。中间六个是实无理点，用 algdep 定极小多项式再枚举 Galois 共轭求和：−39 的 x 满足 x⁴−x³−x²−x+1（经 x+1/x 化为 t²−t−3，域含 √13），−51 与 −91 是二次式，−123 给 5P，−136 是四次，−168 是四次并给 2P。后五个是复点，用 tr(x) = 2Re x、N(x) = |x|² 构造二次式求共轭，−132 则要先消去 s = −1−√11 得四次式 x⁴+2x³+2x²−10x+25。所有点的误差都在 10⁻⁵⁰ 量级。')

heading('3　跨曲线对照', 1)

para('把同一批判别式放到另外两条曲线上，可以看到 u 与 c 的不同性质。')

caption('表 2　同一判别式在三条曲线上的读数')
table([
    ['Δ', '43a1（N = 43）', '61a1（N = 61）', '83a1（N = 83）'],
    ['−3', '3P（u = 3）', '3P′（u = 3）', '惰性'],
    ['−8', '−P', 'w = −1，L = 0', '−P'],
    ['−19', '2P', 'P′（c = 1）', '惰性'],
    ['−88', '3P', 'P′（c = 1）', '未跑'],
], widths=[2.0, 4.4, 4.4, 3.4], aligns=[C, C, C, C], font=9.0)

para('u 是域常数。−3 在 43a1 上给 3P，在 61a1 上给 3P′：两条曲线、两个不同的模形式、两个不同的格，倍数都是 3。所以 u 与 E 无关，它只认域。')

para('c 是曲线相关的。−19 在 43a1 上 c = 2，在 61a1 上 c = 1；−88 在 43a1 上 c = 3，在 61a1 上 c = 1。几何侧逐位跟上（2P 对 2P′，3P 对 P′）。因此 c_Δ 是二元函数 c(E, Δ)，不是只由 Δ 决定的算术不变量——75 号那张表换一条曲线就必须整张重算。这一点以前只是推断，现在有数值：同一个 −88 相差三倍。')

para('归一化也是跨曲线的。三条曲线上都用同一段裸和、同一个 τ 约定、同一个 q，直接落出有理点，误差 10⁻⁷⁶。这说明“不乘 2πi”不是 43a1 的偶然，模块化参数化在这些曲线上的常数都是 1，不需要 Manin 常数修正。')

heading('4　−8：一次误记与撤回', 1)

para('在写这一号之前，我们把 43a1 的 −8 记为 2P，并据此提出一条边界规则：m = u·c·2^ε，ε = 1 当且仅当 8 | Δ 且 h(Δ) = 1。这条规则不成立，原因不是原理，而是读数错了。')

para('三份原始输出给出的都是 (0, −1)：')

caption('表 3　−8 的全部原始记录')
table([
    ['文件', '精度', 'Δ = −8 的输出', '读作'],
    ['_heeg_batch2.res（43a1）', '38 位', '[0.E−38, −1.000000 …]', '−P'],
    ['_heeg38.res（43a1）', '38 位', '[0.E−38, −1.000000 …]（四个 b 全同）', '−P'],
    ['_chk43m8.res（43a1）', '60 位', '[−8.06E−77, −1.000000 …]', '−P'],
    ['_heeg83.res（83a1）', '60 位', '(1, −1)', '−P'],
], widths=[5.0, 2.0, 6.6, 2.0], aligns=[L, C, L, C], font=9.0)

para('在 43a1 上 y² + y = x³ + x²，取负是 (x, y) ↦ (x, −y − 1)，所以 (0, −1) = −P，(0, 0) = P。在 83a1 上 y² + xy = x³ − 2x + 1，取负是 (x, y) ↦ (x, −y − x)，所以 (1, −1) = −P。两条曲线都是 m = 1、c = 1、u = 1，完全一致。')

para('撤回：删去 ε 这一层。所谓“8 | Δ 且 h = 1 时多一个 2”不存在，43a1 与 83a1 在 −8 上都给 −P。−8 从来不是异常，异常是我们对它的记录。')

para('这条经验值得写进流程：原始 .res 文件三处都对，错在把数据提升为规则的那一层。凡是要进文档的数字，应回到 .res 逐位核对，而不是相信上一轮的叙述。')

heading('5　一个不能复用的说法', 1)

para('此前内部叙述里出现过“L/Ω = 2c²”，这是错的，用 43a1 的数一验就露：L(−7) = 2.0609，Ω = 5.4687，比值只有 0.377；即便乘上 √7 也只有 0.9971，不是 1，更不是 2。')

para('正确形式是')

formula('L(E, χ_Δ, 1)·√|Δ| / Ω ∝ c²，　比例常数按曲线变')

para('在 43a1 上这个常数是 0.99707（即 K/Ω），它之所以不是 1，是因为 75 号把 K 定成 √3·L(−3) = 5.45270，而 Ω = 5.46869，两者相差 0.29%。这个 0.29% 不是数值误差，也不能互换。代价是：换成 83a1 时 L√8/Ω = 2.320，无法单独反推整数 c，必须先在同一条曲线上用一个已知参照判别式把常数定住。')

heading('6　遗留', 1)

para('一、九个复点已结，见附录 A。原来写的“障碍是域次数”这句判断错了：域次数正好等于类数，4 到 10，并不算大；真正的问题是拟合时把次数固定成 4，于是 LLL 返回了系数 10¹⁴⁸ 量级的伪关系，还被当成了候选式。判据应该是系数高度，不是残差。')

para('二、−132 的四次式值得单独留着：消去 s = −1 − √11、N = 6 + √11 之后得到 x⁴ + 2x³ + 2x² − 10x + 25，四个根 1.158 ± 1.158i 与 −2.158 ± 2.158i，迹给 3P。这是最早走通的四次复点例子，也是“先估次数、再定多项式次数”这条路线的最初版本。')

para('三、文档归档：73 至 78 号仍只在工作目录，未进 d1 与 d1\\en；67 至 72 号同样是。英文版全部未做。')

heading('7　结论', 1)

para('一、m = u·c，u = |O_K*/±1|。43a1 上 25 个判别式零例外，u 只有 3 与 1 两个取值。')

para('二、u 是域常数。−3 在 43a1 与 61a1 上都给 3 倍，与曲线无关。')

para('三、c 是曲线相关的。同一判别式 −19 在 43a1 给 c = 2、在 61a1 给 c = 1；−88 给 3 与 1。几何侧逐位跟上，所以 c_Δ = c(E, Δ) 是二元函数。')

para('四、−8 的正确读数是 −P，m = 1。ε 规则撤回，理由是数据从未给过 2P，三份原始记录一致。')

para('五、裸和归一化跨 43a1、61a1、83a1 三条曲线成立，无需 Manin 常数。')

para('六、复点的 x 次数等于类数，25 个判别式无一例外；y 又落在 Q(x) 里。这两条是读出九个复点的实际凭据，单独写在 78 号。')

heading('附录 A　25 个判别式的完整读数', 1)

para('按 |Δ| 升序列出。h 是类数，deg x 是模符号点 x 坐标的极小多项式次数，H 是该多项式的系数高度（绝对值最大者）。m 与 c 逐行相等，即 m = u·c 的直接检验，u 只在 −3 一行取 3。')

caption('表 A1　43a1 上 25 个判别式')
table([
    ['Δ', 'h', 'deg x', '模符号点', 'm', 'c', 'u'],
    ['−3', '1', '1', '3P', '3', '1', '3'],
    ['−7', '1', '1', 'P', '1', '1', '1'],
    ['−8', '1', '1', '−P', '1', '1', '1'],
    ['−19', '1', '1', '2P', '2', '2', '1'],
    ['−20', '2', '2', 'P', '1', '1', '1'],
    ['−39', '4', '4', 'P', '1', '1', '1'],
    ['−51', '2', '2', 'P', '1', '1', '1'],
    ['−55', '4', '4', 'P', '1', '1', '1'],
    ['−88', '2', '2', '3P', '3', '3', '1'],
    ['−91', '2', '2', 'P', '1', '1', '1'],
    ['−104', '6', '6', 'P', '1', '1', '1'],
    ['−115', '2', '2', '3P', '3', '3', '1'],
    ['−116', '6', '6', '−P', '1', '1', '1'],
    ['−119', '10', '10', '−P', '1', '1', '1'],
    ['−123', '2', '2', '5P', '5', '5', '1'],
    ['−132', '4', '4', '3P', '3', '3', '1'],
    ['−136', '4', '4', 'P', '1', '1', '1'],
    ['−148', '2', '2', '4P', '4', '4', '1'],
    ['−151', '7', '7', 'P', '1', '1', '1'],
    ['−155', '4', '4', '−P', '1', '1', '1'],
    ['−159', '10', '10', 'P', '1', '1', '1'],
    ['−163', '1', '1', '7P', '7', '7', '1'],
    ['−168', '4', '4', '2P', '2', '2', '1'],
    ['−179', '5', '5', '−P', '1', '1', '1'],
    ['−184', '4', '4', '−3P', '3', '3', '1'],
], widths=[1.8, 1.4, 1.6, 3.2, 1.4, 1.4, 1.4], aligns=[C, C, C, C, C, C, C], font=9.0)

para('九个复点的极小多项式与 y 的线性关系如下。rel 是 lindep([1, x, …, x^{h−1}, y]) 给出的整系数向量，满足 Σ rel_j·x^{j−1} + rel_{h+1}·y = 0，故 y 由 x 唯一定出。')

caption('表 A2　九个复点的极小多项式与 y 的关系')
table([
    ['Δ', 'h', '极小多项式', 'H', 'rel 的最大系数'],
    ['−55', '4', 'x⁴ − x³ + 5x² − x + 1', '5', '3'],
    ['−155', '4', 'x⁴ + 6x³ + 36x² + 50x + 35', '50', '16'],
    ['−184', '4', 'x⁴ + 12x³ + 47x² + 66x + 36', '66', '12'],
    ['−179', '5', 'x⁵ − 7x⁴ + 31x³ − 57x² + 52x − 28', '57', '11'],
    ['−104', '6', 'x⁶ − 2x⁵ + 8x³ + 3x² − 10x − 4', '10', '26'],
    ['−116', '6', 'x⁶ + 4x⁵ + 15x⁴ + 4x³ + 7x² + 1', '15', '14'],
    ['−151', '7', 'x⁷ + 10x⁵ + 16x⁴ + 3x³ + 22x² − 12x − 63', '63', '474'],
    ['−119', '10', 'x¹⁰ − 3x⁹ + 22x⁸ + 18x⁷ − 5x⁶ − 7x⁵ + 3x⁴ − 6x³ − 5x² − 1', '22', '98588'],
    ['−159', '10', 'x¹⁰ + 7x⁹ + 7x⁸ − 55x⁷ − 80x⁶ − 68x⁵ + 28x⁴ − 9x² − 27x + 9', '80', '4289338'],
], widths=[1.6, 1.2, 8.2, 1.4, 3.0], aligns=[C, C, L, C, C], font=8.5)

para('两个高度是两件事，不要混：H 是极小多项式本身的系数高度，很小（10 到 80），所以多项式是真的；rel 的最大系数随 h 涨到 10⁶，说明 x 在高次时不是好生成元，y 作为 x 的多项式要绕很远才能写出来。这不影响判定，因为关系是否成立可以用曲线方程独立验：把十个共轭点逐个代回 y² + y = x³ + x²，残差在 10⁻³⁹⁹ 到 10⁻⁴⁰²，全部成立。')

doc.save(OUT)
print('saved', OUT)
print('paras', len(doc.paragraphs), 'tables', len(doc.tables))