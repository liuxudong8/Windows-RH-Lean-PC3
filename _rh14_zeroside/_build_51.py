# -*- coding: utf-8 -*-
"""生成 51 号 docx：Connes cutoff 下 W_inf 的退化"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\51_Connes_cutoff下W的退化.docx'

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
r = p.add_run('51 号　Connes cutoff 下 W∞ 的退化')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('σ = 0.15 那一行为什么不能与压缩迹对照')
set_run_font(r, cn='楷体', size=12)

para('一句话：上一轮说的“σ = 0.15 那一行对上 Connes，于是阿基米德块封闭”，这句话有三处在逻辑上接不住。'
     '最重要的一处不是数值没对上，而是 49 号那一族高斯函数根本不在定理 1 的定义域内：它的 Fourier 变换恒正，'
     '而定理 1 要求这个值在 i/2 与 0 处为零。'
     '把条件补上重算，pole 从 0.2843 掉到 1.3 × 10⁻⁹，W∞ 只剩 Ω 项的负部，量级 4 × 10⁻⁵。'
     '这一轮把这条算清楚，并订正“封闭”这个词的用法。')

heading('1　被检验的那句话')

para('上一轮的原话是：若 σ = 0.15 的 W = 3.17 × 10⁻³ 与 Connes 的压缩迹对得上，则阿基米德块已经封闭，'
     '可以把全部火力集中到 prime 项。这句话依赖三个隐含前提，本节逐个拆。')

para('前提甲：49 号的 W 与 Connes 的 W∞ 是同一个量。这一点基本成立——W∞ 就是 Weil 显式公式里的阿基米德部分，'
     '即 pole 项减 Ω 项；49 号写的 W 正是 pole − prime − Ω。前提甲没问题。', indent=True)

para('前提乙：49 号的函数满足定理 1 的适用条件。这一点不成立，第 3 节给出。', indent=True)

para('前提丙：W∞ 与压缩迹相等就是“封闭”。这一点也不成立，第 7 节给出：定理 1 给的是 ≥，不是 =。', indent=True)

para('所以这句话要拆成三段：目标量对（甲），对象在域内（乙），等式成立（丙）。甲真，乙假，丙假。'
     '乙和丙是两条独立的错，本轮分别处理。')

heading('2　定理 1 的准确形式')

para('Connes–Consani 2021 的 Theorem 1，按原文条件复述：设 g 是 ℝ₊* 上紧支撑的光滑函数，支撑含于 [2⁻¹ᐟ², 2¹ᐟ²]，'
     '且其 Fourier 变换在 i/2 与 0 处为零。则')

formula('W∞(g * g*)　≥　Tr(ϑ(g) 𝐒 ϑ(g)*)', size=11)

para('其中 𝐒 是 L²(ℝ)ₑᵥ 上到 Sonin 空间的正交投影，Sonin 空间是“函数与其 Fourier 变换在 [−1, 1] 上同时为零”'
     '的那个子空间。左边 W∞ 是标准 Weil 阿基米德项：')

formula('W∞(f)　=　f̂(i/2) + f̂(−i/2) − (1/2π) ∫ f̂(t) Ω(t) dt', size=11)

para('这里 f̂ 是 f 的 Mellin 变换，Ω(t) = log π − Re ψ(1/4 + it/2)。')

para('关键是一个代数事实，它决定整篇文章的走向。f = g * g* 是乘性自卷积，其 Mellin 变换满足 f̂ = |ĝ|²。'
     '因此')

formula('f̂(i/2)　=　|ĝ(i/2)|²　≥　0', size=11)

para('而定理 1 的第二个条件正是 ĝ(i/2) = 0。于是 f̂(i/2) = 0，pole 项恒为零，W∞ 退化成')

formula('W∞　=　− (1/2π) ∫ f̂(t) Ω(t) dt', size=11)

para('这就是全部。定理 1 的那两个条件不是“附加的技术要求”，它们的作用是把 pole 整项删掉。'
     '删掉之后，W∞ 的符号完全由 Ω 的负部决定：Ω(t) 在 t > 4 附近变负并趋于 −∞，而 f̂ ≥ 0，'
     '所以只要 f̂ 的质量落在大 t 一侧，积分就是负的，W∞ 就是正的。')

para('换一句话说：Connes 的“正性”不是“pole 与 Ω 相消剩一点正”，而是“pole 根本不在场，剩下一个负积分再取负号”。'
     '这两种正性的强度完全不同，前者是数值运气，后者是结构。')

heading('3　高斯族不在定义域里')

para('49 号用的是高斯窗：g(u) = C e^(−u²/2σ²)，u = log x。它的 Fourier 变换是')

formula('ĝ(t)　=　C σ √(2π) · e^(−σ²t²/2)　>　0', size=11)

para('恒正。在 t = 0 处等于 C σ √(2π)，在 t = i/2 处等于 C σ √(2π) e^(σ²/8)，两者都不为零，'
     '而且不是小量。以 49 号的归一化 h(0) = σ√π 反推，ĝ(0) = √(2π) σ；σ = 0.15 时这个值是 0.376。')

para('所以高斯族同时违反定理 1 的两条：')

para('一，支撑。高斯在 u 上全轴非零，即 x = e^u 上全轴非零，不是紧支撑，更不在 [2⁻¹ᐟ², 2¹ᐟ²] 之内。', indent=True)

para('二，零点条件。ĝ 恒正，永远不为零，第一个条件就无法满足。', indent=True)

para('这不是“数值差一点”，是对象不在定义域里。49 号那张 σ 扫描表，从 σ = 0.02 到 0.30，'
     '每一行用的都是同一个被排除的族。上一轮说“σ = 0.15 对上了”，比的其实是一个函数族里的某一项'
     '与另一个函数族里的某一项，两者不在同一个定理底下。')

para('这里还有一层：高斯的 Fourier 恒正不是巧合，是它的支撑不紧的直接后果——紧支撑函数的 Fourier 是整函数，'
     '在实轴上取零要成对出现，而对称的高斯没有这种结构。要满足 ĝ(0) = 0，函数必须变号，'
     '即必须有正负两部分。这正是第 4 节构造的出发点。')

heading('4　约束族的构造')

para('取 u 上的紧支撑族')

formula('g(u)　=　(1 − (u/a)²)² · (c₀ + c₁ u + u²)，　|u| ≤ a', size=11)

para('前因子 w(u) = (1 − (u/a)²)² 保证 g 与 g′ 在端点为零，乘上二次因子后仍光滑。两个约束是')

formula('∫ w P du = 0，　　∫ w P e^(u/2) du = 0', size=11)

para('其中 P = c₀ + c₁ u + u²。这是两个线性方程、两个未知数，系数矩阵为')

formula('[ M₀  M₁ ] [c₀]     [ −M₂ ]\n[ E₀  E₁ ] [c₁]  =  [ −E₂ ]', size=11)

para('M_k = ∫ w u^k du，E_k = ∫ w u^k e^(u/2) du。第二个约束正是 ĝ(i/2) = 0，第一个是 ĝ(0) = 0。'
     '解出 a = 0.346 时 c₀ = −0.017102，c₁ = −0.005699，g 在 u = −0.1280 与 u = +0.1337 两处变号，'
     '‖g‖₂ = 0.007888。')

para('g 的 L² 范数是 0.008 量级，比高斯窗小两个数量级。这不是标度问题，是两个约束把 g 的正负两部分'
     '压到几乎抵消——要同时让 ∫g 与 ∫g e^(u/2) 为零，函数必须接近“一阶矩为零”的形态，'
     '剩下的质量自然很小。')

para('取 a ≤ log √2 = 0.3466 保证支撑在 [2⁻¹ᐟ², 2¹ᐟ²] 内。同时 2a ≤ 0.693 略小于 log 2 = 0.6931，'
     '所以 h = g * g 的支撑 [−2a, 2a] 不含 log 2，素数项严格为零（n = 1 处 Λ(1) = 0，n ≥ 2 无点）。'
     '这一点是数值的干净之处：prime 项不是“很小”，是恒等于零。')

heading('5　退化：W∞ 只有 4 × 10⁻⁵')

para('按上节构造四个 a，分别算 pole、Ω 项与 W∞，再用 500 个零点直算零点侧作对照（第 6 节）。表 1 是结果。')

caption('表 1　约束族的阿基米德侧与零点侧（N = 2¹⁵，L = 20，500 个零点，γₘₐₓ = 811.18）', keep=True)
table([
    ('a', 'pole', 'Ω 项', 'W∞ = pole − Ω', '2Σ|ĝ(γₖ)|²', '相对偏差'),
    ('0.200', '5.4e−12', '−4.806e−6', '4.806e−6', '4.837e−6', '6.4e−3'),
    ('0.250', '5.0e−11', '−1.199e−5', '1.199e−5', '1.203e−5', '3.6e−3'),
    ('0.300', '3.1e−10', '−2.431e−5', '2.431e−5', '2.438e−5', '2.9e−3'),
    ('0.346', '1.3e−9', '−4.078e−5', '4.078e−5', '4.089e−5', '2.5e−3'),
], widths=[2.0, 3.0, 3.0, 3.4, 3.0, 1.6], aligns=[C, R, R, R, R, R], font=9)

para('三件事同时出现。', before=4)

para('一，pole 是数值零。1.3 × 10⁻⁹ 相对于 ĝ(0)² 的量级已是离散误差，不是物理量。'
     '这与第 2 节的代数结论一致：ĝ(i/2) = 0 使 f̂(i/2) 恒为零。', indent=True)

para('二，Ω 项恒为负。四个 a 全部为负，量级 10⁻⁶ 到 10⁻⁵。这与 49 号的高斯族正好相反——'
     '那里 Ω 项是正的（σ = 0.15 时 +0.2799）。', indent=True)

para('三，W∞ 就是 −Ω 项，且随 a 增大而增大。a 从 0.20 到 0.346，W∞ 从 4.8 × 10⁻⁶ 涨到 4.1 × 10⁻⁵，'
     '涨了 8.5 倍，但始终在 10⁻⁵ 量级。', indent=True)

para('收敛性单独核过。固定 a = 0.346，网格从 N = 8192 到 32768，W∞ 从 4.05799 × 10⁻⁵ 到 4.07824 × 10⁻⁵，'
     '末两位在变，前四位稳定；L 从 10 到 40（dt 从 0.31 到 0.08），W∞ 在 4.08 × 10⁻⁵ 上不动。'
     '所以 4.08 × 10⁻⁵ 这个数可信到三位。')

para('与 49 号 σ = 0.15 的 3.17 × 10⁻³ 比，小 78 倍。这个倍数不是精度问题，是 pole 从 0.2843 掉到 1.3 × 10⁻⁹ 的结果——'
     '差 8 个数量级。W∞ 之所以只小 78 倍，是因为 Ω 项从正变负，把 pole 掉的份额补回来一部分。')

heading('6　零点侧的独立确认')

para('第 5 节的 W∞ 是“阿基米德侧”算出来的。49 号那套办法的另一半是零点侧：')

formula('W(g)　=　Σ_ρ ĝ(γ_ρ)·ĝ(γ_ρ)　=　2 Σ_{k≥1} |ĝ(γₖ)|²', size=11)

para('因子 2 来自零点成对：ρ = 1/2 ± iγₖ 各贡献一次 |ĝ(γₖ)|²。表 1 最后一列就是右侧的和，'
     '用 500 个零点直接算，与左侧的 pole − Ω 对照。')

para('四行相对偏差 6.4 × 10⁻³ 到 2.5 × 10⁻³，且随 a 单调下降。这个偏差有两个来源：'
     '一是零点截断在 γ = 811，二是 Ω 积分的网格误差。两者都在 10⁻³ 量级，与偏差同阶。'
     '若把零点扩到 2000 个，这一项应该降到 10⁻⁴ 以下，但没有重跑。')

para('这一节的用处不是“再确认一次 49 号”，而是把约束族的 W 钉成两个独立算法的交点：'
     '阿基米德侧给 4.078 × 10⁻⁵，零点侧给 4.089 × 10⁻⁵。两者都对上，说明“pole 恒零 + Ω 负部”这个结构'
     '在数值上是真的，不是积分技巧的产物。')

para('顺带说明一件事：这里没有“相消到 1e-8”那种脆弱性。49 号的相消是两个 0.28 量级的数相减剩 0.0032；'
     '这里是一个 1e-9 的量与一个 4e-5 的量相加。后者不需要高阶相消，因为它本来就没有两个大数。')

heading('7　W 的三层含义')

para('到这一步可以把词分清楚。这一轮涉及三个量，名字都叫“W”，含义不同。')

para('第一层，W(g)：Weil 泛函，含 pole、prime、Ω 三项，等于 2Σ|ĝ(γₖ)|²。49 号算的是这个。', indent=True)

para('第二层，W∞(f)：Weil 泛函的阿基米德部分，即 f̂(i/2) + f̂(−i/2) − (1/2π)∫f̂Ω。在 cutoff 下 prime = 0，'
     '所以 W(g) = W∞(f)。这一层与第一层在 cutoff 下重合。', indent=True)

para('第三层，Tr(ϑ(g)𝐒ϑ(g)*)：Sonin 空间投影上的压缩迹。这是 Connes 真正算的东西，与 W∞ 之间隔着一个 trace remainder。', indent=True)

para('Theorem 1 说的是第二层 ≥ 第三层；Theorem 3 说第三层 = 第二层 + ∫fε，且 ε ≤ 0。'
     '两条合起来就是：')

formula('Tr　≤　W∞，　　两者之差为非正', size=11)

para('所以“阿基米德块封闭”若指 W∞ = Tr，需要 ε ≡ 0。定理不给这个，只给 ≤。'
     '若“封闭”指 W∞ 已由算子侧完全解释，同样需要 ε = 0。两种读法都要等式，而定理只有不等式。')

para('这就是前提丙的错。即使 49 号的 W 与 W∞ 完全相等（在 cutoff 下确实如此），也不能推出“封闭”，'
     '因为封闭要求的是第二层等于第三层，而定理只给 ≥。上一轮把“W 算对了”当成“W∞ = Tr”，中间跳了一步。')

para('再补一句方向性的判断：由于 Tr ≥ 0（它是正算子与投影的迹），而 Tr ≤ W∞，所以 W∞ ≥ 0 是被 Tr 强制出来的，'
     '不是独立的事实。这一层意思在 Connes 的框架里是“正性从算子来”，而不是“正性从数值相消来”。'
     '我们的 49 号是从数值相消看到正性，方向相反；两者能对上是因为都指向同一个 W∞，不是因为方法等价。')

heading('8　判词')

para('五句。')

para('一，“σ = 0.15 对上 Connes”这句话撤回。49 号的高斯族不在定理 1 的定义域：支撑不紧，Fourier 恒正，'
     '两个条件一个都不满足。这是对象层面的排除，不是数值误差。', indent=True)

para('二，定理 1 的两个条件的作用是删除 pole，不是附加技术细节。ĝ(i/2) = 0 推出 f̂(i/2) = |ĝ(i/2)|² = 0，'
     'pole 整项消失，W∞ 只剩 −(1/2π)∫f̂Ω。正性来自 Ω 的负部，不来自相消。', indent=True)

para('三，补上条件后 W∞ 退化到 4.08 × 10⁻⁵（a = 0.346），比 49 号 σ = 0.15 的 3.17 × 10⁻³ 小 78 倍；'
     'pole 从 0.2843 掉到 1.3 × 10⁻⁹，Ω 项从 +0.2799 变到 −4.08 × 10⁻⁵。三个数一起变，说明是结构变化而非标度变化。', indent=True)

para('四，零点侧独立确认：2Σ|ĝ(γₖ)|² 与 pole − Ω 一致到 0.25%~0.64%，且偏差随 a 单调下降。'
     '约束族的 W 是两个算法的交点，不是单边估计。', indent=True)

para('五，“封闭”一词要改。定理 1 给 Tr ≤ W∞，Theorem 3 给 Tr = W∞ + ∫fε 且 ε ≤ 0，'
     '两条都只有不等式。要称封闭必须证 ε ≡ 0，这一步不在定理里。正确的说法是：'
     '在 cutoff 下压缩迹被钉在 [0, 4.1 × 10⁻⁵]，正性平凡成立，而 RH 的实质全在 prime 项活跃的区域，定理不覆盖。', indent=True)

para('把这条与上一轮的 Toeplitz 判决并排放，结论更硬：不是“Toeplitz 搬不动”，是搬过来之后那边本来就接近零。'
     '压缩迹 ≤ 4 × 10⁻⁵，而 49 号在 σ ≈ 0.30 处的 W/pole = 1.5 × 10⁻⁸、prime 已占 pole 的 14%——'
     '那一段恰好在 Connes 的带宽之外。')

heading('9　未核')

para('六条，明确标出。', before=4)

para('一，压缩迹没有算。全文只用了 Theorem 1 给出的上界 Tr ≤ W∞ = 4.08 × 10⁻⁵，'
     '没有构造 Sonin 投影、没有算 Tr 本身。Tr 的真值在 [0, 4.08 × 10⁻⁵] 内的哪一点，本文没有回答。', indent=True)

para('二，加法坐标与乘法坐标的换算只核了 pole 一项。f̂(i/2) = |ĝ(i/2)|² 在乘法坐标成立，'
     'h = g * g 在加法坐标下同样给出 ĥ(i/2) = ĝ(i/2)²；两项一致，但 Ω 项与 prime 项的密度因子没有逐步对齐。', indent=True)

para('三，0.25%~0.64% 的相对偏差没有做尾部估计。500 个零点截在 γ = 811，'
     '若 ĝ 在 t > 811 仍有不可忽略的质量，偏差里有一部分是截断而非网格误差；这一点没有分开。', indent=True)

para('四，约束族只扫了 a ∈ [0.20, 0.346]。a 更小（更窄的支撑）没有做，'
     '而 W∞ 随 a 的变化趋势（单调增）在 a < 0.20 是否继续成立，未核。', indent=True)

para('五，c₀、c₁ 只给了 a = 0.346 一组数值。a = 0.20 与 0.30 的解没有列，'
     'g 的变号点随 a 的移动规律也没有分析。', indent=True)

para('六，Connes–Consani 2024 的 semilocal 篇是否放宽了 ĝ(0) = 0 这个条件，没有核对。'
     '若放宽，第 3 节的“高斯族被排除”需要重新表述——排除的是 2021 那一版的定理，不一定是全部 Connes 路线。', indent=True)

para('支撑材料：_probe_54b_cutoff.py（约束族构造与 W∞）、_probe_54c_cross.py（零点侧直算）、'
     '_probe_54d_coef.py（c₀、c₁ 与变号点）、_probe_54.json 与 _probe_54b.json、_probe_54c.json、'
     '_probe_49o_scan.py 与 _probe_49o.json（49 号 σ 扫描，对照用）、_probe_47_gammas.json（500 个零点）。')

doc.save(OUT)
print('saved', OUT)