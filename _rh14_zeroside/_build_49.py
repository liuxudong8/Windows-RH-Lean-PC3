# -*- coding: utf-8 -*-
"""生成 49 号 docx：Weil 泛函的 r 空间形式"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\49_Weil泛函的r空间形式.docx'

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


def code(text, size=9.5):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(3)
    pf.space_after = Pt(3)
    pf.line_spacing = 1.0
    pf.first_line_indent = Pt(0)
    pf.left_indent = Pt(24)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(text)
    set_run_font(r, cn='宋体', en='Consolas', size=size)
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


def table(rows, widths=None, header=True, aligns=None, font=10.5):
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

# ================= 正文 =================
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(8)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('49 号　Weil 泛函的 r 空间形式')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('Ω 项、四点式、相消深度与单零点还原')
set_run_font(r, cn='楷体', size=12)

para('一句话：上一轮判定的“自相关形式不能从 x 空间搬来、x = 1 是不可逾越的障碍”，本轮作废。障碍不在对象上，在我用的坐标上：把恒等式写在 r = Im ρ 方向而不是 u = log x 方向，跨 x = 1 的支撑照样精确成立，残差三分之一来自第 13 位之后。阿基米德项因此有了闭式，Ω(t) = log π − Re ψ(1/4 + it/2)；自相关的 Weil 泛函成了一个不含零点、可无条件求值的四项式。而它在高斯族上的取值说明了一件比公式本身更要紧的事：正性不是哪一项的符号，是三个正量之差，相消深度一路走到 10⁻⁸。第 6 节再把窗压到第一个零点上：那里能把 γ₁ 单独还原到 10⁻¹³，但压不出临界见证——W 随位置单调增、随宽度单调减，极小值落在退化边界上，恰好为零。')

heading('1　x 空间为什么不通行')
para('设 u = log x，g 实、局部，ĥ(t) = ∫ g(u) e^(−iut) du，h = g ⋆ g̃，则 ĥ(ρ) = |ĝ(γ_ρ)|²，Weil 正性即')
formula('W(g) = Σ_ρ |ĝ(γ_ρ)|² ≥ 0　⟺　RH', size=11)
para('上一轮试图用 ψ 的显式公式搬运，失败了，失败的形态很清楚：')
para('一，ψ 恒等式只在 x > 1 且离开 1 处收敛；它的阿基米德部分含 (1/2) log(1 − x^(−2))，在 x = 1 有对数奇点，在 x < 1 变复。', indent=True)
para('二，自相关 h 的支撑恒在 u ≈ 0，即 x ≈ 1。这一条是结构性的，不是参数选择：h(u) = ∫ g(v) g̃(u − v) dv 的双重积分在 |u| 超过 2 倍支撑半径时为零。所以只要 g 的支撑不是“全在 x > 1 且离开 1”，h 就一定踩在 x = 1 上。', indent=True)
para('三，实测：σ = 0.05 的朴素主值给 W = 0.0275，零点侧独立算 0.0431，偏 36%。', indent=True)
para('上一轮我把第三条读成“结构性障碍”。这个读法是错的。偏差 36% 的原因是我把 (1/2) log(1 − x^(−2)) 硬延拓到 x < 1，而那个延拓本身没有依据；换到 r 空间，同一族函数的残差是 10⁻¹⁶。判词撤回，理由记在这里：错误的不是对象，是坐标系。')

heading('2　Ω 的推导：矩形、镜像、平移')
para('正确的载体是 ξ 而非 ψ，方向是 r 而非 u。取 F(s) = ĥ(−i(s − 1/2))，它对 ĥ 的整性与偶性完全继承，而 ĥ = |ĝ|² 是整函数。取对称矩形')
formula('Re s ∈ [−δ, 1 + δ]，　Im s ∈ [−T, T]，　0 < δ < 1', size=11)
para('在 Re s > 1 上 ξ 的对数导数没有奇点，可以展开：')
formula('ξ(s) = (1/2) s(s−1) π^(−s/2) Γ(s/2) ζ(s)', size=11)
formula('ξ′/ξ(s) = 1/(s−1) + 1/s − (1/2) log π + (1/2) ψ(s/2) + ζ′/ζ(s)', size=11)
para('矩形围道内只有 ξ 的零点。两条竖边的积分用 ξ(s) = ξ(1 − s) 配对：零点是 ρ 与 1 − ρ 成对，F 满足 F(1 − s) = F(s)（因 ĥ 偶），于是左竖边的贡献与右竖边相等，总和是右竖边的两倍。T → ∞ 时两条水平边衰减为零。这就把全部零点项压到一条右竖边上：')
formula('Σ_ρ F(ρ) = −(2 / 2π) Re ∫ ξ′/ξ(1 + δ + it) · ĥ(t − i(1/2 + δ)) dt', size=11)
para('此时 ĥ 还带着 −i(1/2 + δ) 的移位，数值上不可用。把这条竖边从 Re s = 1 + δ 平移到 Re s = 1/2：途中只跨过 s = 1 这一个极点（ξ′/ξ 在 s = 0 也有 1/s，但平移路径不经过 0），残数给 F(1) = ĥ(−i/2)，镜像那一半给 ĥ(i/2)。平移同时把 ĥ 的移位清成零，这正是要它的理由。')
para('落到 Re s = 1/2，写 s = 1/2 + it。两个单极点项合并：')
formula('1/(1/2 + it) + 1/(−1/2 + it) = −2it / (1/4 + t²)', size=11)
para('实部恒为零。这是整个推导的关键一步：换到临界线，s = 0 与 s = 1 这对极点恰好抵消，只剩 s = 1 在平移时被跨过的那一次残数。剩下的 Γ 部分给 (1/2)ψ(1/4 + it/2) − (1/2) log π，乘上镜像的 2 与前因子，恰当系数正好是 1：')
formula('Ω(t) = log π − Re ψ(1/4 + it/2)', size=12)
para('ζ′/ζ 那一项单独算。在临界线上 ζ′/ζ(1/2 + it) = −Σ_n Λ(n) n^(−1/2−it)，取实部后与 ĥ 的余弦积分配对，用')
formula('∫ ĥ(t) cos(t log n) dt = π [h(log n) + h(−log n)]', size=11)
para('与前置的 −1/π 相消，系数为 1 而非 2π。于是')
formula('Σ_ρ ĥ(γ_ρ) = ĥ(i/2) + ĥ(−i/2) − Σ_n (Λ(n)/√n) [h(log n) + h(−log n)] − (1/2π) ∫ ĥ(t) Ω(t) dt', size=11)
para('三点说明。第一，Ω 以“减”出现，与早前 26 点拟合给出的 c₁ ≈ −1、c₂ ≈ log π 一致，那条旧旁证现在有了闭式解释。第二，这条式子对 h 的支撑位置没有任何要求：h 踩在 x = 1 上，甚至中心就在 u = 0，都成立。第三，符号由数值定，推导只定结构与常数；下面第 3 节的九点是真正的判据。')

heading('3　九点验证')
para('取 ĥ(t) = e^(−a r²)，对应的 h 是 (4πa)^(−1/2) e^(−u²/4a)，中心在 u = 0，全部踩在 x = 1 上。a 从 0.006 扫到 1.2，跨三个数量级。零点侧用 500 个零点（γ_max = 811.18）逐项求和，精度 30 位。')
caption('表 1　恒等式在 ĥ = e^(−a r²) 族上的检验（h 中心在 u = 0）', keep=True)
table([
    ('a', 'pole', 'prime', 'Ω 项', '右端合计', '零点侧', '残差'),
    ('0.0060', '2.003002', '0.000000', '1.200633', '0.802369', '0.802369', '−5.6e−16'),
    ('0.0100', '2.005006', '0.000017', '1.705593', '0.299396', '0.299396', '−5.6e−17'),
    ('0.0200', '2.010025', '0.004820', '1.968122', '0.037083', '0.037083', '6.9e−18'),
    ('0.0500', '2.025157', '0.115828', '1.909237', '0.000092', '0.000092', '−3.0e−17'),
    ('0.1000', '2.050630', '0.325611', '1.725019', '0.000000', '0.000000', '−1.9e−16'),
    ('0.2000', '2.102542', '0.603035', '1.499508', '0.000000', '0.000000', '−4.4e−16'),
    ('0.4000', '2.210342', '0.941698', '1.268643', '0.000000', '0.000000', '−1.3e−15'),
    ('0.8000', '2.442806', '1.393278', '1.049528', '0.000000', '0.000000', '−3.7e−14'),
    ('1.2000', '2.699718', '1.769878', '0.929840', '0.000000', '0.000000', '−3.5e−13'),
], widths=[2.2, 2.6, 2.6, 2.6, 2.6, 2.6, 2.6],
   aligns=[C, R, R, R, R, R, R], font=9.5)
para('a = 0.1 那一行是决定性的，四个数可以手算：2.050630 − 0.325611 − 1.725019 = 0.000000。', before=4)
para('残差随 a 增大而增大（10⁻¹⁶ → 10⁻¹³），它是精度效应而非公式偏离：a 越大 h 越窄、零点侧的求和越依赖高处的零点，而零点只取到 γ = 811。a = 0.006 时 h 的宽度 √(4a) ≈ 0.155，零点项的贡献 0.80，十一位有效数字全对。')
para('到这里可以下第一个判词：Ω 项推导正确，符号为减，常数 log π 的系数为 1。')

heading('4　自相关的四点式')
para('现在把 ĥ 换成自相关的 ĥ = |ĝ|²，即 h = g ⋆ g̃。第 2 节的式子逐字照搬——它对任意实 h 成立，而 g ⋆ g̃ 正是实偶 h——得到')
formula('W(g) = ĥ(i/2) + ĥ(−i/2) − Σ_n (Λ(n)/√n) [h(log n) + h(−log n)] − (1/2π) ∫ ĥ(t) Ω(t) dt', size=11)
para('右端不含零点。这是本轮真正要到的东西：一个对任意 g 都能无条件求值的 Weil 泛函。四项各有名字，依次为极点项、素数和项、阿基米德项，与左边的零点项对照。')
para('取 g 为高斯窗、ĥ(t) = 2πσ² e^(−σ² r²)（于是 h(u) = σ√π e^(−u²/4σ²)），独立算两边：')
caption('表 2　W(g) 的四点式与零点侧对照（高斯窗）', keep=True)
table([
    ('σ', '四点式', '零点侧', '相对偏差'),
    ('0.05', '0.043136', '0.043136', '3.2e−16'),
    ('0.08', '0.028918', '0.028918', '1.2e−16'),
    ('0.10', '0.018812', '0.018812', '1.3e−15'),
    ('0.15', '0.003170', '0.003170', '8.9e−15'),
    ('0.20', '0.000170', '0.000170', '8.8e−13'),
], widths=[3.0, 4.4, 4.4, 4.4], aligns=[C, R, R, R], font=10)
para('σ ≥ 0.30 时两边都落在 10⁻⁸ 以下，相对偏差失去意义（1.5e−8 对 ~0），只能说绝对残差小于 10⁻⁸。这是 mpmath 25 位与零点截断共同的底，不是公式失效。', before=4)
para('这一栏的意义要看清：σ = 0.05 时零点侧只靠 γ₁ = 14.13 附近几个零点撑着，四点式一个零点都没用，照样对到 10⁻¹⁶。这不是“数值巧合”，四项式与零点项是同一个对象的两种算法。')

heading('5　相消深度：正性是三个正量之差')
para('四点式一写出来，正性的位置就变了。上一轮我以为阿基米德项是个大负数，把 W 顶起来。实测不是。三点都同阶，W 是它们的差：')
caption('表 3　W 的三项分解（高斯窗，σ 扫描）', keep=True)
table([
    ('σ', '极点项', '素数和', 'Ω 项', 'W', 'W / 极点项'),
    ('0.02', '0.005027', '0.000000', '−0.038097', '0.043124', '8.6e+0'),
    ('0.04', '0.020114', '0.000000', '−0.025803', '0.045917', '2.3e+0'),
    ('0.06', '0.045280', '0.000000', '0.006280', '0.039000', '8.6e−1'),
    ('0.08', '0.080554', '0.000000', '0.051636', '0.028918', '3.6e−1'),
    ('0.10', '0.125978', '0.000001', '0.107166', '0.018812', '1.5e−1'),
    ('0.12', '0.181608', '0.000050', '0.171036', '0.010523', '5.8e−2'),
    ('0.15', '0.284338', '0.001252', '0.279916', '0.003170', '1.1e−2'),
    ('0.18', '0.410462', '0.007713', '0.402119', '0.000629', '1.5e−3'),
    ('0.20', '0.507707', '0.017491', '0.490045', '0.000170', '3.4e−4'),
    ('0.25', '0.797766', '0.068226', '0.729537', '0.000003', '3.7e−6'),
    ('0.30', '1.156709', '0.163196', '0.993513', '< 1e−8', '1.5e−8'),
], widths=[2.0, 3.0, 2.8, 2.8, 2.8, 2.8], aligns=[C, R, R, R, R, R], font=9.5)
para('读这张表有四件事。', before=4)
para('一，σ = 0.25 那一行，0.7978 − 0.0682 − 0.7295 = 3 × 10⁻⁶，相消五点四个数量级；σ = 0.30 处相消到八位。W 恒正，但它不是任何一项剩下的零头，是三项互相咬合后的极窄余量。', indent=True)
para('二，Ω 项不是恒负的。它在 σ ≈ 0.055 处变号：σ ≤ 0.04 时为负，且负得比极点项大（σ = 0.02 时 −0.0381 对 0.0050），这一段的正性由它单独承担；σ ≥ 0.06 之后它转正，正性转由“极点项大于素数和加 Ω”来承担。所以“阿基米德正性”不是一句话，是一个变号的量，方向随尺度翻转。', indent=True)
para('三，素数和项在大 σ 端长起来最快（0.30 时 0.163，占极点项的 14%），它是唯一带符号竞争的一项——(Val) 对它盲，这里它却是全场最活跃的。', indent=True)
para('四，W / 极点项从 8.6 走到 1.5 × 10⁻⁸。这条衰减就是“Weil 正性为什么难”的定量形态：任何只估一项、或只按一项的符号定界的路线，碰到的都是 O(1) 的量，而答案住在它的第 8 位小数上。42 号说行列式只能给“≤”，这里是同一句话在对象层的实体。')

heading('6　压到 γ₁ 上：分辨率够，但没有临界见证')
para('第 5 节表 3 的右边是 σ 增大、W 变小。一个自然的猜想是往反方向走：把 ĥ 的质量压在第一个零点 γ₁ = 14.134725 上，能不能逼出一个临界见证——即一个使 W 贴着零、又把三项都顶到同阶的 g。本轮把这件事做了。答案是不能，但过程中拿到两样确定的东西：一个求积陷阱，一次单零点还原。')
para('取双峰族')
formula('ĥ(t) = e^(−a(t−m)²) + e^(−a(t+m)²)，　h(u) = (1/π)√(π/a) e^(−u²/4a) cos(mu)', size=11)
para('它对 t 偶、对 u 实，ĥ ≥ 0 且 ĥ(0) = 2；m 是压的位置，1/√a 是窗宽。')

heading('6.1　一个求积陷阱', level=3)
para('第一版把 Ω 积分换成 s = √a (t − m) 再算。结果随截断从 4.18 飘到 6.45；a = 0.01、m = 0 时给出 ω = 4.179，而正确值应是单峰的两倍 3.411。')
para('原因不在公式，在换元。Ω 的极点在 ψ(1/4 + it/2) 的极点处，即 t = i(1/2 + 2k)。换元把它送到 s = √a (i/2 − m) ≈ −√a m + i√a/2；a = 10⁻⁴、m = 14.13 时就是 −0.1413 + 0.005i，紧贴积分线。tanh-sinh 加密到多少位都收敛不了，因为它收敛的对象本身不存在。')
para('改成在 t 上直接分段积分，断点取 (−half, 0, half)，half = m + 10/√a，全部 21 行对到 10⁻¹⁶。这条要记下来，因为它不是一次性事故：任何把 Ω 拉到高频的缩放换元都会踩它，而 a 越小越致命。')

heading('6.2　单零点可被还原', level=3)
para('a = 0.5 时窗宽 1.41，与零点间距 6.9 同量级，只有 γ₁ 有贡献：ĥ(γ₂) = e^(−0.5·(21.022−14.135)²) = e^(−23.7)。零点侧给')
formula('W = 2.000000', size=11)
para('一个零点，两个共轭各一份权重 1。四点式那一侧：pole = ĥ(i/2) + ĥ(−i/2) = 0.000000（因 |i/2 − γ₁| = 14.14，e^(−0.5·199.6) = 0），prime = −1.355290，Ω 项 = −0.6447，于是')
formula('0 − (−1.355290) − (−0.6447) = 2.000000，　相对偏差 3.3 × 10⁻¹³', size=11)
para('这是本轮唯一的正面结论：一个零点可以被素数与 Γ 合起来还原。素数项与 Ω 项各自都不是零点，合起来才是；分辨率在单零点尺度上够用，不是只在大尺度上平均成立。')

heading('6.3　宽度：W 随 a 减小而增大', level=3)
para('固定 m = γ₁，把窗从 1.41 收到 100：')
caption('表 5　ĥ 压在 γ₁ 上，扫宽度（m = 14.134725）', keep=True)
table([
    ('a', 'pole', 'prime', 'Ω 项', 'W（四点式）', 'W（零点侧）', '相对偏差'),
    ('0.5', '0.000000', '−1.355290', '−0.6447', '2.000000', '2.000000', '3.3e−13'),
    ('0.1', '0.000000', '−0.594588', '−1.4228', '2.017431', '2.017431', '2.2e−16'),
    ('0.02', '0.071004', '−0.008979', '−2.8939', '2.973881', '2.973881', '1.5e−16'),
    ('0.01', '0.538411', '−0.000031', '−3.5289', '4.067301', '4.067301', '4.4e−16'),
    ('0.001', '3.276101', '0.000000', '−14.2466', '17.522654', '17.522654', '4.1e−16'),
    ('0.0001', '3.920971', '0.000000', '−101.3683', '105.289255', '105.289255', '5.4e−16'),
], widths=[2.0, 2.5, 2.5, 2.4, 2.6, 2.6, 2.2],
   aligns=[C, R, R, R, R, R, R], font=9.5)
para('W 从 2 涨到 105，量级约 a^(−1/2)。原因是几何的：窗宽放到 1/√a，区间内的零点个数按密度 ⟨n⟩ 线性增长，而每个零点贡献 ĥ(γ_ρ) ≈ 1，于是 W ≈ 2⟨n⟩√(π/a)。γ ≈ 14 处密度 0.127，到 γ ≈ 200 处 0.54；a = 10⁻⁴ 时 √(π/a) = 177.2，实测 W = 105.29，折合 ⟨n⟩ ≈ 0.30，与密度随高度上升一致。', before=4)
para('顺带看清 pole 的衰减：它按 e^(−a γ₁²) 走，a > 0.05 之后已是零。也就是说在窄窗这一侧，正性完全由 prime 与 Ω 两家的竞争承担，极点项退场。')

heading('6.4　中心：单调，无临界', level=3)
para('固定 a = 0.01，把中心从 0 推到 γ₄：')
caption('表 6　ĥ 的双峰中心扫过零点（a = 0.01）', keep=True)
table([
    ('m', '0', '3', '7', 'γ₁', 'γ₂', 'γ₄'),
    ('W', '0.598792', '0.786881', '1.594838', '4.067301', '6.442979', '8.731334'),
    ('深度', '8.1e−2', '1.2e−1', '4.8e−1', '1.0', '1.0', '1.0'),
], widths=[2.2, 2.5, 2.5, 2.5, 2.5, 2.5, 2.5], aligns=[C, C, C, C, C, C, C], font=9.5)
para('深度 = |W| / (|pole| + |prime| + |Ω|)。W 对 m 严格单调增，深度单调升到 1.0——三项同号相加，一点相消都没有。压在零点上不是把 W 压低，是把相消抹平。', before=4)
para('这两条合起来就定了位：W 对 m 单调增、对 a 单调减。所谓“最坏 g”因此不在零点附近，而在反方向——m = 0、a → 0，即表 3 的左端。而那里 W → 0，正性平凡到没有任何内容。')

heading('6.5　这条路堵死', level=3)
para('被否掉的是一条具体策略：先找使 W 最小的 g，再证它 ≥ 0，从而把 RH 化成一条极值不等式。这条策略没有极值点可用——极小值落在退化的边界上，而边界上 W 恰为零。')
para('这与第 5 节的方向判断一致，只是更硬：压力不在“更靠近零点”那一侧，而在“更靠近低频的临界带宽”那一侧（σ ≈ 0.3、W / 极点项 ≈ 1.5 × 10⁻⁸）。')

heading('7　判词')
para('五句。')
para('一，Ω 项确定：Ω(t) = log π − Re ψ(1/4 + it/2)，在恒等式中以“减”出现，九点残差 ≤ 3.5 × 10⁻¹³。26 点拟合的 c₁ ≈ −1、c₂ ≈ log π 得到闭式解释，那条旧旁证可以收进档案。', indent=True)
para('二，x = 1 的“结构性障碍”撤回。它在 x 空间是真的，在 r 空间不存在。跨 x = 1 的族（h 中心在 u = 0）九点全过，精度 10⁻¹⁶。上一轮那 36% 是延拓错误，不是对象缺陷。', indent=True)
para('三，W(g) 有闭式：四点式，不含零点，与零点侧独立对照对到 10⁻¹³ 以内（σ ≤ 0.2）。对象层第一次有了一个可以无条件求值的泛函。', indent=True)
para('四，正性是三正量之差，不是某一项的符号。相消深度随 σ 从 10⁻² 走到 10⁻⁸；Ω 项在 σ ≈ 0.055 变号，小尺度端由它的负值承担正性，大尺度端由极点项与素数和的竞争承担。', indent=True)
para('五，压到 γ₁ 上不给临界见证。W 对 m 单调增、对 a 单调减，下确界落在 m = 0、a → 0 的退化边界上，而那里 W 恰为零。单零点可被素数与 Γ 还原到 10⁻¹³，但还原不等于判据。', indent=True)
caption('表 4　五条判据的状态变化', keep=True)
table([
    ('项', '上一轮', '本轮', '裁定'),
    ('Γ 项', '只有积分形式，符号未定', 'Ω = log π − Re ψ(1/4 + it/2)，符号为减', '确定'),
    ('跨 x = 1', '结构性障碍，36% 偏差', 'r 空间成立，残差 1e−16', '撤回'),
    ('W(g)', '无法计算', '四点式，不含零点，对到 1e−13', '闭合'),
    ('正性来源', '阿基米德项托底', '三项相消，Ω 变号', '改写'),
    ('最坏 g', '待做', 'W 对 m 增、对 a 减，下确界在低频且为零', '此路堵死'),
], widths=[2.6, 5.2, 6.4, 2.6], aligns=[C, L, L, C], font=9.5)

heading('8　未核')
para('六条，明确标出，不含混。', before=4)
para('一，只测了高斯族与双峰族（外加 ĥ = e^(−ar²) 的九点）。恒等式对任意实偶 h 应成立，但数值上只在这些族上钉住；非高斯 ĥ（多峰、紧支撑、带振荡的）未测。', indent=True)
para('二，σ ≥ 0.3 时两边都在 10⁻⁸ 以下，相对偏差无意义，只能说绝对残差 < 10⁻⁸。这条下限的构成（mpmath 位数、零点截断、求积误差）没有分离。', indent=True)
para('三，推导只定结构与常数，符号与系数以数值为准。其中 1/(1/2 + it) + 1/(−1/2 + it) = −2it/(1/4 + t²) 这一步我手算核过；但整条链的严格化（水平边衰减的阶、平移时 ξ′/ξ 在无穷远处的控制）没有写出，只写了骨架。', indent=True)
para('四，a < 10⁻⁴ 未扫。更窄时 h 的振幅 (1/π)√(π/a) 进到 10³，Ω 的积分区间扩到 10⁴ 量级，零点侧参与求和的项数也成倍增长，相对精度会不会重新掉下来，未测。', indent=True)
para('五，“W 对 m 单调增”只在 a = 0.01 一个宽度上验了六点，没有对 a 全扫。若单调性普遍成立，应当能从 h 的相位结构（cos(mu) 与素数位置的相干）直接看出，这一步没做，所以第 6.5 节的定位目前是经验结论。', indent=True)
para('六，表 5 的 a^(−1/2) 只是量级判断；⟨n⟩ = 0.30 是由 W 反推的折算值，没有独立算过零点密度在该区间上的加权平均。', indent=True)
para('支撑材料：_probe_49n_verify.py（恒等式九点 + W 对照）、_probe_49o_scan.py（σ 扫描，输出 _probe_49o.json）、_probe_49p_worst.py（双峰族压 γ₁，输出 _probe_49p.json）、_probe_49p_diag.py（Ω 求积诊断）、_probe_49h_final.py（单侧恒等式，支撑“支撑离开 x = 1”时的 1.9 × 10⁻¹⁴）、零点缓存 _probe_47_gammas.json（500 个，γ_max = 811.184359）。')

doc.save(OUT)
print('saved', OUT)