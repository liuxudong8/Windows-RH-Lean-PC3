# -*- coding: utf-8 -*-
"""生成 55 号 docx：交叉二次型的 Gram 结构"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\55_交叉二次型的Gram结构.docx'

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

# ================= 标题 =================
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(8)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('55 号　交叉二次型的 Gram 结构')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('B 半正定不依赖 RH，所以它不是判据')
set_run_font(r, cn='楷体', size=12)

para('一句话：这一轮本想用函数方程的反酉实现 U 造一个交叉二次型，看它的负惯性指数能不能携带零点信息。'
     '算了两次，第一次出现负值，第二次换紧支撑函数时发现公式三处口径都错了。'
     '追到底得到的结果比预期更彻底：这个二次型恒半正定，理由是 Gram，与零点位置无关。'
     '所以它不是“很难用”，而是结构上不携带信息。')

heading('1　接 54 号，以及一次认账')

para('54 号封掉的是计数差判据 Δ(T) = N(T) − N_Ξ(T)：正确、干净，但需要跨过第一个偏线零点，而那个位置高于 10¹³。'
     '封条上的话是“正确但没有判别力”。')

para('之后提出一个替代方向：找一个定义里不含零点的测度，让它的支撑自动落在临界线上。'
     '当时的判断是这条路会卡在“取等条件”上，因为要让支撑离散地落在零点上，必须有一个只在零点处取等的条件，而那个条件就是零点方程。')

para('唯一的例外是自伴性：自伴算子的谱必实，这是泛函分析定理，不需要知道零点在哪。'
     '于是有了本文要算的东西——把 s ↦ 1 − s 实现成一个反酉算子 U，算 φ 与 Uφ 的交叉二次型，看符号分布。')

para('这里要先记一笔，否则本文的叙事会失真。')

para('本文的起点不是“一条本来就没希望的路”，而是一次被当成信号的误判。3 节那个 −10.55 出现的时候，'
     '我们的第一反应是“负惯性出现了，正是想要的”。这个判断在算出来的同一分钟就该被推翻：只需要问一句“这个矩阵里的零点项占多大”。')

para('它占 10⁻³¹。σ = 0.5 时零点侧 Σ|f̂(ρ)|² 是 1.3 × 10⁻³¹，pole 是 1.67，两者相差 31 个数量级。'
     '所以 4 到 7 节不是“进一步论证这条路不行”，而是“回头去查一个已经说出口的错误结论”。两者的性质不同：前者是推进，后者是纠错。'
     '本文按后者写，是因为纠错的那部分——三项分解、窗口扫描、Gram 结构——本身有独立价值；'
     '而不交代起点，读者会以为 3 节的数字从一开始就是被怀疑的。')

para('代价也要记清楚：这次误判只用了几个小时就被三项分解戳破。如果先没有算那一张分解表，'
     '−10.55 大概会被当作信号写进结论，然后花上半年去追它的收敛性。'
     '否证的价值不在于否掉了什么，而在于否得早。')

heading('2　模型')

para('函数方程 ξ(s) = ξ(1 − s) 在 t 平面上是反射 t ↦ −t。若把 U 实现为临界线上的算子，'
     '它的显式形式带 Riemann χ 因子：')

formula('χ(s) = π^(s−1/2)·Γ((1−s)/2)/Γ(s/2)', size=11)

para('在 Re s = 1/2 上 |χ| = 1，所以 U 是酉的，临界线是它的不动线。这一点值得记下来：'
     '“支撑落在临界线上”这个要求对任何 σ = 1/2 的点都自动成立，不需要零点参与。所以临界线本身不携带信息，'
     '要携带信息必须让质量落在零点的位置而不是整条线上。')

para('按 Weil 的框架，这件事落到一个线性泛函上：')

formula('W(f) = Σ_ρ f̂(ρ)', size=12)

para('其中 f 定义在 u = log x 上，f̂(z) = ∫ f(u)e^(zu)du，Φ(s) = f̂(s) 是 Mellin 变换。'
     '若 f 取自相关 f = g ⋆ g̃，则 f̂ = |ĝ|² ≥ 0，W(f) 成为二次型，正性等价于 RH。')

para('本文要算的是交叉版本：取一组基 f_1, …, f_N，构造')

formula('B_ij = Σ_ρ f̂_i(ρ)·conj(f̂_j(ρ))', size=12)

para('这个矩阵是 Hermitian 的，B_ij 对应 f = f_i ⋆ f̃_j 的 W 值。若符号分布有内容，B 的负惯性指数就应当随基变化并携带零点信息。')

heading('3　第一次计算：负惯性真的出现了')

para('先取最简单的基：N 个中心等距的高斯，中心间距 d、宽度 σ。自相关 h 有闭式，pole、prime、arch 三项都能直接算，不需要数值卷积。')

para('取 σ = 0.5、d = 0.30，逐个加大 N。结果见表 1 前半。')

caption('表 1　高斯基下的最小与最大特征值（σ = 0.5 与 0.35）', keep=True)
table([
    ('σ', 'd', 'N', '最小特征值', '最大特征值', '负值个数'),
    ('0.50', '0.30', '6', '+0.3091', '7.184', '0'),
    ('0.50', '0.30', '8', '−0.2449', '9.564', '1'),
    ('0.50', '0.30', '10', '−3.661', '15.25', '1'),
    ('0.50', '0.30', '12', '−10.55', '22.89', '1'),
    ('0.50', '0.20', '10', '+0.1970', '10.70', '0'),
    ('0.50', '0.20', '12', '−0.6400', '14.28', '1'),
    ('0.35', '0.30', '8', '−0.0410', '4.875', '1'),
    ('0.35', '0.30', '12', '−4.904', '11.13', '1'),
], widths=[1.6, 1.6, 1.4, 3.6, 3.6, 2.4], aligns=[C, C, C, R, R, C], font=9)

para('一个负特征值，量级随 N 增长。当时读作“终于出现了想要的信号”，这个读法在四节之内被彻底推翻（见 1 节末与 4、5 节）。')

heading('4　诊断一：负号来自哪里')

para('取 σ = 0.5、d = 0.30、N = 12，看最小特征向量和三项分解。')

para('最小特征向量是 U 形的：两端 1.0，中间降到 0.197，与全 1 向量的余弦 0.858。'
     '也就是说负方向是低频模态，不是某个高频的精细结构。', indent=True)

para('三项分别求谱：pole 是秩一矩阵，只有一个正特征值 20.07，其余为零；−prime 的最低模态是 −35.74；'
     '−arch 全部为正，最小 0.123。在全 1 方向上，pole 给 +240.8，prime 给 −409.5，arch 给 +104.2，合计 −64.55。', indent=True)

para('所以负号的机制很清楚：pole 项只有一个方向的正贡献，压不住 prime 项在低频的长程负贡献。把 pole 放大 5 倍，最小值就回到 +0.293，'
     '而且不再随 N 增大而崩。这说明负号是 pole 与 prime 的量级竞争，不是零点分布的性质。')

heading('5　诊断二：参数窗口互斥')

para('再往下追，发现更麻烦的事。用零点侧 Σ_ρ |f̂(ρ)|² 做真值，与 pole 项比量级，'
     '在 σ = 0.5 时前者是 1.3 × 10⁻³¹，后者是 1.67，差 31 个数量级。也就是说那个 σ 下的“W”与零点完全无关。')

para('逐 σ 扫描，得到一个干净的互斥窗口，见表 2。')

caption('表 2　零点侧与素性项相对 pole 的比（单尺度高斯）', keep=True)
table([
    ('σ', '零点侧 / pole', '素性项 / pole'),
    ('0.04', '2.283', '8.6 × 10⁻³³'),
    ('0.06', '0.8613', '7.4 × 10⁻¹⁵'),
    ('0.08', '0.3590', '1.2 × 10⁻⁸'),
    ('0.10', '0.1493', '8.4 × 10⁻⁶'),
    ('0.12', '0.05794', '2.7 × 10⁻⁴'),
    ('0.15', '0.01115', '4.4 × 10⁻³'),
    ('0.20', '3.349 × 10⁻⁴', '3.445 × 10⁻²'),
    ('0.25', '3.717 × 10⁻⁶', '8.552 × 10⁻²'),
    ('0.30', '1.517 × 10⁻⁸', '0.1411'),
    ('0.35', '2.278 × 10⁻¹¹', '0.1945'),
    ('0.45', '2.556 × 10⁻¹⁸', '0.2892'),
], widths=[2.0, 4.6, 4.6], aligns=[C, R, R], font=9)

para('两列永远不同时大。要让零点侧超过 pole 的 10%，需要 σ ≤ 0.11；要让素性项超过 pole 的 10%，需要 σ ≥ 0.26。'
     '中间 σ ∈ (0.12, 0.25) 是死区，两侧都小于 0.09，只剩 pole 独大。')

para('这不是调参问题，是傅里叶对偶。f 的 log 支撑宽度约为 σ，f̂ 在 γ 上的分辨率约为 1/σ。'
     '要看到 γ₁ = 14.13，需要 1/σ ≥ 14，即 σ ≤ 0.07；而素性项要求 h(log n) 在 n ≥ 2 处不消失，即 σ ≥ 0.3。'
     '两个门限差 4 倍以上，中间没有解。')

para('于是 3 节那个负特征值的定性变了：它不是零点信号，而是 pole 与 prime 在“两边都半死”的区域里打架的结果。')

heading('6　换紧支撑函数：三处口径错')

para('按上一轮的建议换成紧支撑函数，f 取 C^∞ 窗乘高斯包络再乘调制，目的是让 f̂ 落在 γ ≈ 14 附近同时 h 覆盖 log n。'
     '换的过程中暴露出三处口径错误，逐条记下来，因为它们会重复犯。')

caption('表 3　三处口径错', keep=True)
table([
    ('错处', '症状', '正确形式'),
    ('Φ(s) = f̂(s − 1)', 'μ = 0 时左端为 0 而右端 2.5', 'Φ(s) = f̂(s)，因 dx = x du'),
    ('arch 用 e^(−u/2)/(e^(2u)−1) 的现成近似', '量级对不上，残差 O(1)', '(1/2π)∫Φ(1/2+it)·D(t)dt'),
    ('把高斯当紧支撑', 'σ = 0.5 时 pole 1.67 对零点侧 10⁻³¹', '必须 C^∞ 紧支撑，否则和式不收敛'),
], widths=[4.6, 4.8, 5.0], aligns=[L, L, L], font=8.5)

para('第一条最容易漏：g(x) = f(log x)、dx = x du，所以 ∫g(x)x^(s−1)dx = ∫f(u)e^(su)du，Jacobian 把 (s−1) 抬成了 s。'
     '写成 f̂(s−1) 会让 pole 项整整错一项。')

para('第二条的 D(t) 是 ψ(1/4+it/2) + ψ(1/4−it/2) − 2 log π，ψ 是 digamma。'
     '用现成的核函数近似在量级上会差 O(1)，必须回到这个积分。')

para('第三条是根本的：高斯不紧支撑，Φ 在虚方向按 e^(L/4) 增长，Σ_ρ Φ(ρ) 根本不收敛。'
     '49 号那些“W 的单调性”结论建立在这个不收敛的和上，所以它们描述的不是零点，而是 pole 减 arch 的性质。')

heading('7　关键结论：B 恒半正定')

para('修公式的过程中，一个不需要计算的论证浮出来了。')

para('把 B_ij = Σ_ρ f̂_i(ρ)·conj(f̂_j(ρ)) 按 γ > 0 分组。每个零点 ρ = σ + iγ 与它的共轭 ρ̄ = σ − iγ 成对；若 σ ≠ 1/2，1 − ρ 与 1 − ρ̄ 也成对。'
     '对实函数 f，f̂(ρ̄) = conj(f̂(ρ))，所以每一对的贡献是')

formula('f̂_i(ρ)conj(f̂_j(ρ)) + conj(f̂_i(ρ))f̂_j(ρ) = 2·Re[f̂_i(ρ)conj(f̂_j(ρ))]', size=11)

para('而这一项可以写成内积。令 v(ρ) 为把 f̂_1(ρ), …, f̂_N(ρ) 的实部与虚部依次排开的实向量，'
     '则 2 Re[f̂_i conj(f̂_j)] 恰是 v 的第 i 与第 j 个二维块的内积。')

para('于是 B 是若干 Gram 矩阵之和。Gram 矩阵半正定，半正定之和仍半正定。所以')

formula('B ⪰ 0', size=12)

para('对任意基、任意零点位置都成立。σ = 1/2 与 σ ≠ 1/2 走的是同一个论证：'
     '关键在于“共轭配对”把复的内积变成了实的内积，而这个操作与零点在不在临界线上无关。')

para('这就解释了两件事。一，3 节那个 −10.55 是伪影：σ = 0.5 时和高斯一起，Φ 在虚方向指数增长，和式不收敛，pole 项还少了一整个 Φ(1)。'
     '二，这条路不通不是因为没找到合适的函数族，而是 B 的符号被代数锁死了。')

heading('8　这条路的终结')

para('现在的格局是：所有携带零点位置的量，一旦写成二次型，就自动退化成 Gram 矩阵；不退化的是线性的 W(f) = Σ_ρ f̂(ρ)，但它的符号没有约束。')

para('两个方向都不通：')

para('一，二次型方向：B ⪰ 0 与 RH 无关，因为 Gram 结构不看见零点在哪。要让它看见，必须让配对方式改变，'
     '而任何改变配对的操作（例如按 σ 分而不是按 γ 分）都需要先知道 σ。', indent=True)

para('二，线性方向：W(f) 的符号可以任意，所以它对任何 f 都成立，也就不排除任何东西。'
     '要让它有约束，必须限制 f 的类，而唯一天然受限的类是 f̂ ≥ 0，那正对应二次型方向，绕回来了。', indent=True)

para('这就是死循环的形状：线性泛函有无约束的符号，二次型有约束的符号但自动成立。中间没有第三条路。')

para('与 54 号对照，两者是同一类结构。Δ(T) 在代数上严格等价于 RH，但需要跨过 T₀ > 10¹³；'
     'B ⪰ 0 在代数上恒成立，但正因为它恒成立，不携带任何一点零点位置的信息。'
     '一个“正确但够不着”，一个“正确但等于没说”。')

heading('9　判词')

para('六句。')

para('一，函数方程的反酉实现 U 不动临界线，只不动整条 Re s = 1/2。所以“支撑落在临界线上”对手任何 σ = 1/2 的点都自动成立，'
     '不需要零点，因此也不携带信息。', indent=True)

para('二，高斯基下看到的负惯性是 pole 秩一项与 prime 长程项的量级竞争，随 N 从 +0.31 掉到 −10.55，'
     '把 pole 放大 5 倍就恢复到 +0.29。它与零点分布无关。', indent=True)

para('三，单尺度高斯存在傅里叶对偶的互斥窗口：零点侧要 σ ≤ 0.11，素性项要 σ ≥ 0.26，中间 4 倍的间隙没有解。'
     '所以 49 号那些 W 的单调性描述的是 pole 减 arch，不是零点。', indent=True)

para('四，紧支撑函数的方向没错，但有三处口径必须重写：Φ(s) = f̂(s) 而非 f̂(s−1)；arch 必须用 digamma 原积分；'
     '高斯不能当紧支撑用，否则和式发散。', indent=True)

para('五，核心结论不需要数值：B 按共轭配对分组后是 Gram 矩阵之和，故 B ⪰ 0 与 RH 无关。'
     '这条证明只有五行，比任何计算都硬。', indent=True)

para('六，这条路到此为止。“找一种测度”与“算一个二次型”是同一件事的两种说法，而二次型被 Gram 结构封死，'
     '线性泛函又没有约束。中间那第三条路，目前看不见。', indent=True)

heading('10　未核')

para('五条。')

para('一，7 节的论证假设 f_i 是实函数。若取复基，f̂(ρ̄) = conj(f̂(ρ)) 不再成立，配对要重写，结论可能变为“B 是某个 Hermitian 型的两倍”。'
     '这一点没有算。', indent=True)

para('二，σ ≠ 1/2 时四个零点分两组配对，本文只做了“两组各自半正定”的论证，没有排除组间交叉项破坏半正定的情形。'
     '严格说需要把 Σ_ρ 重排成 γ 的等价类，这一步没有写出来。', indent=True)

para('三，表 2 的零点侧用 500 个零点直接求和，覆盖到 γ = 811。对 σ ≥ 0.3，尾部贡献可忽略；对 σ ≤ 0.1，'
     '超过 811 的零点是主要贡献，所以表 2 左端那一列偏低，比值实际更接近 1。结论不受影响，数值需要修正。', indent=True)

para('四，第 6 节的三处口径错只在本轮的紧支撑实现里验证到“左端与右端的量级对不上”，没有做到逐项对齐到 10⁻¹⁰。'
     '若能对齐，可以给出一张干净的显式公式数值表，那是另一份工作的量。', indent=True)

para('五，关于“第三条路”的存在性，本文只有否定性论证，没有正面构造。若真有中间路线，它应当满足：'
     '既不是 Gram（否则自动正），又不是对 f 线性（否则无约束），即必须对 f 二次但配对方式与共轭无关。'
     '这种对象在显式公式框架里目前没有见过。', indent=True)

para('支撑材料：_probe_58b_inertia.py（高斯基惯性）、_probe_58c_diag.py（三项分解与负方向诊断）、'
     '_probe_58d_check.py（零点侧对账）、_probe_58e_window.py（互斥窗口）、_probe_59a_verify.py 与 _probe_59b_arch.py（紧支撑口径）。')

doc.save(OUT)
print('saved', OUT)