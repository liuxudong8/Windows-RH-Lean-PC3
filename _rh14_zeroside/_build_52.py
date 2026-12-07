# -*- coding: utf-8 -*-
"""生成 52 号 docx：t 平面围道与矩-支撑闭环"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\52_t平面围道与矩支撑闭环.docx'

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


def table(rows, widths=None, header=True, aligns=None, font=9.5):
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

# ================= 标题 =================
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(8)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('52 号　t 平面围道与矩—支撑闭环')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('精度墙的两层，以及每四个矩一个机器精度点')
set_run_font(r, cn='楷体', size=12)

para('一句话：50 号说的“精度墙 m ≈ 11”是两件事叠在一起被当成了同一件事。第一层是 Ξ 的 Taylor 系数算不准，'
     '这一层换一个平面就拆掉了——把 Cauchy 圆从 s 平面搬到 t 平面，解析半径从 0.40 变成 14.13，'
     '同一个矩的精度差 10²⁷。第二层是“矩回到支撑”这个逆映射本身的条件数，它没有被拆，但它不是硬门槛，'
     '只是要随阶数一起加采样点数。把两层分开之后，只用 Ξ 的四十个矩、完全不输入任何零点信息，'
     '前五个零点可以算到双精度极限，第八个到 3.6 × 10⁻⁷。')

heading('1　那堵墙原本被读成什么')

para('50 号的结论是：p_j 的双算法端到端一致到 10⁻⁵ 以下，Carleman 条件成立，但精度墙在 m ≈ 11，'
     '所以第三个零点起的还原落在 10⁻² 量级，不够用。当时对这一堵墙的解释是“Ξ 的 Taylor 系数在 m 大时算不准”。')

para('这个解释只说对了一半，而且是对数值来源的那一半。50 号算 p_j 的办法是：在 s = 1/2 + z 平面上取一个以 s = 1/2 为圆心、'
     '半径 r 的 Cauchy 圆，先算 ζ(1/2 + s) 与 Γ(1/4 + w) 的 Taylor 系数，卷积成 ξ 的系数，再换到 Ξ，'
     '最后对 log Ξ 做幂展开取 t^(2j) 项。')

para('问题在于这个圆的位置。ζ 在 s = 1 有一个极点，它到圆心 s = 1/2 的距离只有 1/2。'
     'Cauchy 圆不能越过极点，所以 r ≤ 0.40 是一条硬边界，r = 0.45 时 m = 8 就崩到 −0.55。'
     '换句话说，50 号的墙有一半不是 ζ 的系数不好算，而是圆被极点顶死了。')

heading('2　坐标错置')

para('Ξ(t) = ξ(1/2 + it) 是整函数。ξ 的定义里那个 s(s − 1) 因子，作用就是把 ζ 在 s = 1 的极点消掉；'
     'ξ(1) = 1/2 ≠ 0，整条竖线上 ξ 只在 s = 1/2 ± iγₖ 处取零。')

para('所以在 t 平面上没有极点可贴。解析半径由最近的零点决定，而最近的零点是 γ₁ = 14.1347。'
     '同一个对象，换一个坐标，圆的半径从 0.40 变成 14.13，差三十倍。')

para('量级差不是线性的。Cauchy 估计给 |a_m| ≤ M(R)/R^m，两边的 R^(2j) 之比是 (14.13/0.40)^(2j)。'
     '取 j = 10，这个比是 (35.3)²⁰ ≈ 10²⁷。这就是“同一件事在两个坐标里差 10²⁷”的来源，'
     '不是估计技巧，是极点位置本来就该被消掉却被当成了边界。')

heading('3　围道的正确写法')

para('p_j 是 log Ξ 的 Taylor 系数，定义为 p_j = −j·[t^(2j)] log Ξ。系数可以写成围道积分：')

formula('[t^(2j)] log Ξ = (1/2πi) ∮ log Ξ(t) / t^(2j+1) dt', size=11)

para('取圆 |t| = R，参数化 t = R e^(iθ)，得到纯 Fourier 系数：')

formula('p_j = −j · R^(−2j) · (1/2π) ∫₀^(2π) log Ξ(R e^(iθ)) · e^(−2ijθ) dθ', size=11)

para('这一步的合理性依赖一个事实：在 |t| < γ₁ 内 Ξ 无零点，所以 log Ξ 在圆内单值，主分支绕一圈相位回到原点，'
     '系数分解唯一。数值上取 M 点梯形，误差按 e^(−cM) 衰减，比任何幂次截断都快。')

para('这个式子里没有任何 ζ 的 Taylor 系数，也没有卷积。它只需要在圆上能算 Ξ 的值，而 Ξ 一行的 zeta、gamma、'
     'pi 幂都是现成的。这就是它比 50 号干净的地方：不要在 ζ 的奇点旁边展开，要在 Ξ 的整性上展开。')

heading('4　复现：十二个矩')

para('先验证它算出来的就是同一批 p_j。取 R = 10、M = 256，与 50 号 Taylor 法的十二个值对照，表 1。')

caption('表 1　t 平面围道与 50 号 Taylor 法的对照（R = 10，M = 256）', keep=True)
table([
    ('j', '围道', 'Taylor 法', '相对偏差'),
    ('1', '2.310499e−02', '2.310499e−02', '1.3e−15'),
    ('2', '3.717260e−05', '3.717260e−05', '8.4e−15'),
    ('3', '1.441739e−07', '1.441739e−07', '2.4e−14'),
    ('4', '6.630317e−10', '6.630317e−10', '1.9e−15'),
    ('5', '3.213664e−12', '3.213664e−12', '8.6e−15'),
    ('6', '1.587693e−14', '1.587693e−14', '8.3e−15'),
    ('7', '7.903326e−17', '7.903326e−17', '2.6e−15'),
    ('8', '3.946471e−19', '3.946471e−19', '2.7e−15'),
    ('9', '1.973265e−21', '1.973265e−21', '3.7e−08'),
    ('10', '9.872165e−24', '9.872165e−24', '3.9e−08'),
], widths=[1.4, 4.4, 4.4, 2.8], aligns=[C, R, R, R], font=9)

para('前八个到 10⁻¹⁵，后两个是 3.7 × 10⁻⁸，但这不是围道的误差，是我引用的 Taylor 值只给了七位有效数字。'
     '所以这十二个矩是同一个东西，围道没有引入新对象。')

heading('5　能到多高')

para('围道本身不设阶数上限，上限由 R 与采样点数决定。R 越大 R^(−2j) 越狠，但 R 不能到 γ₁ = 14.13，'
     '因为圆上就要碰到零点，log Ξ 会在那里发散。取 R = 10 与 R = 12 两组，用 p_(j+1)/p_j 是否平滑趋于 y₁ 做自检验。')

para('这个检验的边界要先说清楚：p_(j+1)/p_j → y₁ 是“最大谱点主导”的必然，任何支撑在 [0, y₁] 里的测度都满足它，'
     '所以它证明的是数值没有坏，不证明支撑就是 {yₖ}。这一点不能混。')

caption('表 2　比值收敛（y₁ = 5.005244 × 10⁻³）', keep=True)
table([
    ('j', 'p_j（R = 12）', 'p_j / p_(j−1)', '比 / y₁'),
    ('5', '3.213664e−12', '4.846924e−03', '0.968'),
    ('10', '9.872165e−24', '5.002960e−03', '1.000'),
    ('20', '9.738798e−47', '5.005243e−03', '1.000'),
    ('30', '9.610764e−70', '5.005242e−03', '1.000'),
    ('40', '9.484416e−93', '5.005244e−03', '1.000'),
    ('50', '9.359728e−116', '5.005244e−03', '1.000'),
], widths=[1.4, 4.4, 4.0, 2.6], aligns=[C, R, R, R], font=9)

para('R = 10 干净到 j = 40，第 41 阶比值跳到 4.965 × 10⁻³，之后逐步发散；R = 12 到 j = 50 比值恒为 1.000。'
     '所以“矩的可得阶数”从 50 号的 11 提到了 50 以上，这是实测，不是外推。')

para('第二条路，函数方程两侧匹配，在这一步被判为不独立。t 平面的围道已经用了 Ξ 的完整定义，'
     '而函数方程是 ξ 定义的一部分，自动在里面；再用 ξ(s) = ξ(1 − s) 做“两侧匹配”，'
     '只能在 s 平面上把计算量减半，是加速，不是新的精度来源。真正把墙推开的只有换坐标这一件事。')

heading('6　从矩回到支撑：闭环')

para('矩算出来了，下一步是它到底能不能还原支撑。做法是：把 y 尺度归一到 u = y / y₁，'
     '取权重 u dν 的矩 m_j = p_(j+1) / (p₁ y₁^j)，对 Hankel 矩阵解首一正交多项式，'
     '取 Rayleigh 商得 Jacobi 参数 aₙ、bₙ，最后求 N × N 三对角矩阵的特征值。特征值就是 N 点 Gauss 节点，'
     '乘回 y₁ 再取 1/√ 就是零点。')

para('这里必须用高精度：Hankel 矩阵的元素跨十几个数量级，float64 在 N ≥ 7 就开始出负数。全程用 mpmath，'
     '工作精度随 N 提到 300 位。')

heading('7　三处数值坑')

para('第一版跑出来全是错的，而且错得很整齐——节点全部挤在 0.002 到 0.006 之间，一个都不接近 14.13。'
     '三个错误各自独立，都值得记下来，因为它们长得都不像错误。')

para('一，DFT 的基函数写成了常量。om = [exp(−2πi / M) for _ in range(M)]，列表里每个元素都是同一个数，'
     '因为循环变量用了下划线，k 根本没进公式。结果等于把 log Ξ 在每个点上乘同一个相位再求平均，'
     '所有高阶系数一起塌掉。', indent=True)

para('二，尺度因子漏了 y₁^j。归一化到 u = y / y₁ 之后，矩应该是 m_j = p_(j+1) / (p₁ y₁^j)，'
     '我写成了 p_(j+1) / p₁。差一个 y₁^j，在 j = 19 时是 10⁻⁴⁴。表现出来不是“算错”，'
     '而是“算出一个完全自洽但尺度错了的测度”——特征值全在 10⁻⁵ 量级，看上去像个正经分布。', indent=True)

para('三，首一条件写错。要的是“u^n 的系数等于 1”，然后 n 个正交条件解出前 n 个系数；'
     '我写成了 ⟨Pₙ, u^n⟩ = 1。首一只约束最高次系数，不约束这个内积，后者一般不等于 1。'
     '这一条最隐蔽，因为它只在 n ≥ 3 时才表现出来，n = 1、2 两种写法碰巧同解。', indent=True)

para('三条修完之后，N = 3 时 x₁ 就到 1.2 × 10⁻³、N = 6 到 2.9 × 10⁻⁹。这说明问题一直都在实现上，'
     '不在“墙”上——如果真有精度墙，N = 3 不该这么好。')

heading('8　N = 20：两层墙的分离')

para('把采样从 M = 256 提到 1024（梯形混叠从 10⁻¹¹ 降到 10⁻⁴³），矩取 40 个，工作精度提到 300 位，扫 N = 12 到 20。'
     '表 3 是相对误差。')

caption('表 3　从 40 个矩还原的零点（M = 1024，dps = 300）', keep=True)
table([
    ('N', 'x₁', 'x₂', 'x₃', 'x₄', 'x₅', 'x₆'),
    ('12', '1.3e−16', '3.9e−15', '5.8e−11', '2.1e−06', '7.2e−05', '3.7e−03'),
    ('14', '0', '1.7e−16', '1.3e−14', '4.3e−09', '4.0e−07', '1.7e−04'),
    ('16', '1.3e−16', '0', '1.4e−16', '1.7e−12', '4.0e−10', '9.6e−07'),
    ('18', '0', '3.4e−16', '2.8e−16', '5.8e−16', '2.8e−13', '3.3e−09'),
    ('20', '0', '1.7e−16', '1.4e−16', '3.5e−16', '0', '4.7e−12'),
], widths=[1.4, 2.2, 2.2, 2.2, 2.2, 2.2, 2.2], aligns=[C, R, R, R, R, R, R], font=8.5)

para('三件事。')

para('一，N = 20 时前五个零点到双精度极限。表里的“0”不是巧合，是相对误差低于 1.1 × 10⁻¹⁶，'
     '即 14.1347、21.0220、25.0109、30.4249、32.9351 这五个数被完整复现，不是逼近。'
     '第 6 个到 4.7 × 10⁻¹²，第 7 个到 7.6 × 10⁻⁹，第 8 个到 3.6 × 10⁻⁷。', indent=True)

para('二，第二层墙在 N = 20 没有碰到。上一轮在 N = 20 出现负主元，是 M = 512 的采样精度只有 10⁻²²、'
     '不够 p₃₉ 用；提到 1024 之后 20 × 20 的 Hankel 全程正定，一个警告都没有。'
     '所以两层墙在这里被干净地分开了：第一层是 Ξ 的系数精度，围道已经解决；第二层是逆映射的条件数，'
     '它跟 N 一起涨，但没有硬门槛，只要采样点数与工作精度跟着加。', indent=True)

para('三，定量律是每四个矩换一个机器精度点。20 个矩给 5 个，18 个给 4 到 5 个，16 个给 4 个，14 个给 3 个。'
     '如果只要求到 10⁻⁹ 这一档，则是每两个矩一个点（x₆ 在 N = 12 时 10⁻³，到 N = 20 才 10⁻¹²）。'
     'x₆ 那一列每加一级精度乘 30 到 50，x₇ 乘 30，属同一族几何律，没有哪一列卡住。', indent=True)

para('把这三条合起来，可以下一个干净的陈述：只输入 Ξ，不输入任何零点信息，四十个矩换到前五个零点到双精度、'
     '第八个到 10⁻⁷。这个陈述此前不成立，因为 50 号的矩只到 m ≈ 11，那时能还原的是前两个点。')

heading('9　判词')

para('五句。')

para('一，50 号的“精度墙 m ≈ 11”要拆成两层。第一层是 Ξ 的 Taylor 系数精度，根子是 s 平面上的圆被 ζ 的极点顶在 0.40；'
     '换到 t 平面，Ξ 是整函数，半径到 14.13，同一批系数差 10²⁷。这一层已经拆掉。', indent=True)

para('二，t 平面围道复刻了 50 号的十二个矩，前八个到 10⁻¹⁵。R = 12 时 p_(j+1)/p_j 到 j = 50 仍恒为 1.000，'
     'R = 10 到 j = 40 开始发散。矩的可得阶数从 11 提到 50 以上。', indent=True)

para('三，函数方程两侧匹配这条路不独立。t 平面围道已经用了 ξ 的完整定义，函数方程自动在内；'
     '再拿它做匹配只能在 s 平面上省一半计算，不产生新精度。', indent=True)

para('四，第二层墙是 Hankel 逆映射的条件数，不是“矩不准”。它在 N = 12 到 20 之间没有出现，'
     '只要采样点数与工作精度随 N 加。因此“能走多远”现在由 M 与 dps 决定，不再由数学障碍决定。', indent=True)

para('五，闭环成立：40 个矩、N = 20，前五个零点到双精度，第八个到 3.6 × 10⁻⁷，全程不碰零点位置。'
     '这一步的意义不在数值本身，在于它把“从 Ξ 能不能读到零点”从设想变成了可执行的流程，'
     '并且给出了代价函数——四个矩一个点。', indent=True)

para('顺带订正一件事：此前那句“每多两个矩多还原一个点”是从 x₁、x₂ 两列外推的，没有用 x₃ 之后的实测确认。'
     '现在的实测是：到 10⁻⁹ 档，每两个矩一个点；到机器精度档，每四个矩一个点。两个说法都对，但对应不同精度要求，'
     '混用会高估。')

heading('10　未核')

para('六条，明确标出。', before=4)

para('一，N = 25 没有做。要 50 个矩、M = 2048、dps 500，预计能把 x₉ 到 x₁₁ 推进 10⁻⁹，'
     '同时第一次真正探到第二层墙的位置。本文停在 N = 20，墙的确切位置未知。', indent=True)

para('二，R 只扫了 10 与 12。R 到 13、13.5 的极限没有试，而 R 越接近 γ₁ = 14.1347，R^(2j) 的增益越大，'
     '但圆上越接近零点、log Ξ 越大，两者的最优折中点没有找。', indent=True)

para('三，log Ξ 的分支处理不严。M = 256 时实测绕圆一周的相位残差是 0.145，不是严格的 0。'
     '这个残差只进 c₀（常数项），不进 c_(2j)（j ≥ 1），所以不影响本文的矩；但若以后要算 log Ξ 的常数项，'
     '这一段要重做。', indent=True)

para('四，y₁ 用的是已知值 1/γ₁²（一百位），没有让围道独立复算。它是归一化尺度，不进矩的代数，'
     '但若两边独立算而结果不一致，说明有一边错——这一步没有做。', indent=True)

para('五，矩与 Taylor 法的一致性只在 j ≤ 12 核过。j = 13 到 50 只有 p_(j+1)/p_j → y₁ 这一条自检验，'
     '没有独立的第二算法对照。若某一阶同时被两种误差污染而比值仍然平滑，这个检验看不出来。', indent=True)

para('六，零点侧对照只到前八个。500 个零点的缓存截在 γ = 811，第 8 个之后虽然仍有值，'
     '但 N = 20 的节点已经覆盖到 γ ≈ 56，再往后的还原精度会被缓存截断混淆，本文没有分开。', indent=True)

para('支撑材料：_probe_57_tcontour.py（首版围道，R = 10）、_probe_57b_high.py（R = 10 与 12 的比值收敛）、'
     '_probe_57c_loop.py（闭环首版与三处坑）、_probe_57d_scanN.py（N = 3 到 12 扫描）、'
     '_probe_57e_n20.py（M = 1024、N = 12 到 20）、_probe_57_p.json 与 _probe_57_p_high.json（矩缓存）、'
     '_probe_47_gammas.json（500 个零点）、_probe_52.json（50 号的 Taylor 矩，对照用）。')

doc.save(OUT)
print('saved', OUT)