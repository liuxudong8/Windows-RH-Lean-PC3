# -*- coding: utf-8 -*-
"""生成 47 号 docx：平方化的落点——+1 在极点，不在相位"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\47_平方化的落点.docx'
FIG = r'C:\proj2\_rh14_zeroside\_probe_47_phase.png'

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
    pf.space_before = Pt(3)
    pf.space_after = Pt(3)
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


def figure(path, width_cm=15.0):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(6)
    pf.space_after = Pt(2)
    pf.line_spacing = 1.0
    pf.keep_with_next = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(path, width=Cm(width_cm))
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
r = p.add_run('47 号　平方化的落点：+1 在极点，不在相位')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('从 Lean 归档定位 steps 4/6，并否掉上一轮那条猜想')
set_run_font(r, cn='楷体', size=12)

para('一句话：上一轮我提出一个未核猜想——把 G 写成 Σ_ρ f̂(ρ) 再平方，那个 +1 或许正好落在相位上。本轮把它验掉了，结论相反。+1 是极点项，不是零点项；平方之后它变成 |ĝ(1)|²，仍在极点上。而平方化的代价是精确的：Σ_ρ |f̂(ρ)|² = c₀x，其中 c₀ = 2 + γ − log 4π ≈ 0.0462，正好是源稿 P.22 引用的那个常数。主项是 x，平方和是 0.046x，同阶，无间隙。')

heading('1　两个来源，两件事')
para('第一件。前一轮引到源稿 P.20 的自述：“Steps 4 and 6 (positivity W(f) ≥ 0 … obtained from a determinant) … These are an earlier form of our first step. In the final argument the statement ‘an upper bound excludes zeros’ is the Landau-type lemma of §I.1.” 即：Weil 型的二次正性曾经是第一步，后来被 Landau 型的一次上界换掉。我说要去 Lean 归档里找 steps 4/6 的实体，本轮去了。')
para('第二件。同一轮我留下一条未核的判断：“46 号的 +1 系数在这里的角色，就是 Q 的核；要验它，得把 G 写成 Σ_ρ f̂(ρ) 再平方，看 +1 是否正好落在 f̂(ρ) 的相位上。” 本轮把它做成可算的判据并跑了数。')
para('结果：第一件找到的东西比预期更硬，但方向不同；第二件被否掉。下面分开写。')

heading('2　归档体检：七处定位')
para('归档根为 F:\\F\\BSD_GRH_RH\\RH_14\\lean\\src，其下 Formalism 一层含 18273 个文件。按源稿 §III.9 直接点名的四个文件名（WeilJacquetShalikaLaw、CuspRapidDecay、WeilSiegelFormulaUnitary、SiegelEisensteinContinuation）全部命中，确认源稿引用的就是这棵源码树。再按“无零点区、显式公式、正性、零点检测”四条线索筛，得到七处与本题直接相关的模块。')
caption('表 1　Lean 归档中的七处定位')
table([
    ('模块（省略根与 Formalism 前缀）', '内容', '出口类型'),
    ('ZetaNonvanishing\\RHofHalfPlane.lean', '归约定理：(∀s, Re s > 1/2 ⇒ ζ(s) ≠ 0) ⇒ RH', '归约，已证'),
    ('ZeroFreeRegion\\Statement.lean', '1 − c/log(|t|+2) ≤ Re s ⇒ ζ ≠ 0；附对数导数界与 PNT', '终点'),
    ('LandauZeroFreeBounds\\…\\Positivity.lean', '3 + 4cosθ + cos2θ = 2(1+cosθ)² ≥ 0；三条：单特征、实特征、双特征', '单侧正性'),
    ('Development\\…\\WeightedFejerPositivity.lean', 'Fejér 权重加权和的下界 J/4 − 3/4', '二次正性，出口仍是下界'),
    ('Development\\…\\ExplicitFormulaDirichletZerosRightHalf.lean', '截断显式公式，误差 O((u/T + √u·q³)log²(quT))', '上界'),
    ('Development\\…\\ZetaZeroDetect.lean', 'Möbius 探测器：‖Σ_{Q³<n≤Q⁶}(…)n^{−ρ}‖ ≥ 1/2', '下界，单侧'),
    ('Development\\…\\HermitianFormFiniteZerosOnLineCmExt.lean', 'Hermite 型 qR(x + t·y) = 0 的 t 集有限', '定义性'),
], widths=[6.4, 6.4, 3.0], aligns=[L, L, C], font=9.5)
para('两点判读。第一，归档的 RH 侧终点不是 RH，是“零自由区 c/log + 对数导数界 + PNT（Korobov 型误差）”这一组经典结果；RH 从未被当作目标定理陈述。第二，归档里确实有一个货真价实的二次正性——Fejér，但它的结论是一列余弦加权和的下界 J/4 − 3/4，用途仍是排除零点。也就是说：二次型在归档里出现过，落点仍是排除。', before=4)
para('至于 steps 4/6 本身，归档里没有对应模块。这个“没有”不是遗漏，是结构性的：归档的 RH 终点既不是 RH，就不会有“把零点逼到线上”那一步的实体。')

heading('3　那条归约定理：RH 的全部剩余内容是一条假设')
para('这是本轮最实质的发现。定义在 ZetaRealNonvanish.lean 第 74 行：')
formula('RHofHalfPlane : Prop := ((∀ s : ℂ, 1/2 < s.re → ζ(s) ≠ 0) → RiemannHypothesis)', size=11)
para('定理 riemannHypothesis_of_zero_free_halfPlane 已经证出这个蕴含。证明只有两步：函数方程 ζ(s) = χ(s)ζ(1 − s) 把左半平面镜像到右半平面；平凡零点 s = −2m 由 cos(πs/2) 的零点与 Γ 极点单独处理，其中负奇整数 −(2m+1) 用 ζ(−(2m+1)) ≠ 0 的初等判别排除。')
para('这意味着在整个形式化框架里，RH 被压缩成一条假设：')
formula('(H)　∀ s ∈ ℂ,　Re s > 1/2　⇒　ζ(s) ≠ 0', size=11)
para('除此之外没有剩余。函数方程那一半是免费的、无条件的，且已经在 Lean 里关掉了。这与前几轮反复说的“AM–GM 的免费一半”是两回事，必须分清：免费的是对称性，不是估计。')

heading('4　宽度的账：一条会张开的口子')
para('归档证到的区域下边界是 1 − c/log(|t| + 2)，随高度升高趋近于 1；需要的是 Re s > 1/2，宽度恒为 1/2。真正空着的是')
formula('1/2 < Re s < 1 − c / log(|Im s| + 2)', size=11)
para('这块区域的宽度是 1/2 − c/log(|Im s| + 2)，随 |Im s| → ∞ 单调增到 1/2。注意方向：它随高度变宽，不是变窄。所以“把 Re s ∈ [1/2, 1] 内的零点验证到高度 H”这类计算永远补不满——补了 H，H 以上照样空着，且空得更多。')
para('这条账把一件事钉死了：正性工具的可用域由收敛域决定，收敛域给出的宽度是 c/log 量级；而目标需要的宽度是常数 1/2。两者不是常数倍的差，是函数与常数的差。Fejér 与 Landau 都越不过这条线。')

heading('5　恒等式与数值验证')
para('把 G 写成零点和的显式公式。对 x 不是素数幂的情形，')
formula('G(x) = ψ(x) − x = −Σ_ρ x^ρ/ρ − log 2π − ½ log(1 − x^{−2})', size=11)
para('取 ρ = 1/2 + iγ，把 γ 与 −γ 配对，和变成实数：')
formula('G(x) = −2√x · Σ_{γ>0} cos(θ_γ) / √(1/4 + γ²) − log 2π − ½ log(1 − x^{−2})，　θ_γ = γ log x − arctan(2γ)', size=11)
para('其中用到 1/(1/2 + iγ) 的实部为 (1/2)/(1/4 + γ²)、虚部为 −γ/(1/4 + γ²)，故相位里出现 arctan(2γ) 而非 0。用前 500 个零点（γ_max = 811.18）逐点核，18 个 x 值全部相符。')
caption('表 2　恒等式的逐点验证（ψ 由筛法精确求和）')
table([
    ('x', 'ψ(x) − x', '零点侧', '差'),
    ('50', '−0.5146', '−0.5324', '−0.0178'),
    ('80', '−0.5355', '−0.4637', '0.0718'),
    ('120', '−2.6133', '−2.4877', '0.1256'),
    ('180', '−0.1441', '−0.1827', '−0.0386'),
    ('260', '−2.9579', '−2.9557', '0.0021'),
    ('380', '−0.0647', '0.7331', '0.7978'),
    ('550', '−6.9530', '−6.8465', '0.1065'),
    ('800', '−7.2710', '−7.0710', '0.2000'),
    ('1 200', '−6.7538', '−4.8845', '1.8693'),
    ('1 800', '1.8874', '4.0505', '2.1631'),
    ('2 600', '−15.3476', '−15.1276', '0.2200'),
    ('3 800', '7.8135', '7.0739', '−0.7397'),
    ('5 500', '−13.8103', '−5.1090', '8.7013'),
    ('8 000', '−12.7122', '−13.0450', '−0.3329'),
    ('12 000', '−23.4949', '−21.5030', '1.9919'),
    ('20 000', '−23.4893', '−31.5424', '−8.0531'),
    ('32 000', '−104.9438', '−102.8156', '2.1282'),
    ('50 000', '−14.0423', '−13.7911', '0.2512'),
], widths=[3.0, 4.2, 4.2, 3.6], aligns=[C, R, R, R])
para('x ≤ 260 时差 ≤ 0.13。随 x 增大误差上升，量级与截断 O(x log²T / T) 一致而更小；x = 5 500 与 2×10⁴ 两处偏大（8.70、−8.05），原因是截断尾项，未逐因拆开，列入未核。', before=4)
para('这条恒等式是后面全部计算的地基：从现在起，“+1 在哪里”是一个可以直接算的数，不是措辞问题。')

heading('6　相位检验：+1 不在相位上')
para('设 f̂(ρ) = −x^ρ/ρ，定义三个量：')
formula('A(x) = Σ_ρ f̂(ρ)　　Q(x) = Σ_ρ |f̂(ρ)|²　　L(x) = Σ_ρ |f̂(ρ)|', size=11)
para('A 是和的模，Q 是平方和，L 是全相干上界。三个判据：若相位随机，|A|/√Q ≈ 1；若全相干，|A|/√Q ≈ √N；相干度 |A|/L 则从 1/√N 走到 1。取 N = 500，√N = 22.36。')
caption('表 3　十八个 x 上的相位比与相干度')
table([
    ('x', '|A| / √Q', '|A| / L', 'x', '|A| / √Q', '|A| / L'),
    ('50', '0.881', '0.0495', '1 200', '0.420', '0.0236'),
    ('80', '0.733', '0.0412', '1 800', '0.663', '0.0372'),
    ('120', '0.283', '0.0159', '2 600', '1.244', '0.0699'),
    ('180', '0.589', '0.0331', '3 800', '0.690', '0.0388'),
    ('260', '0.331', '0.0186', '5 500', '0.211', '0.0118'),
    ('380', '0.630', '0.0354', '8 000', '0.598', '0.0336'),
    ('550', '1.019', '0.0573', '12 000', '0.857', '0.0482'),
    ('800', '0.883', '0.0496', '20 000', '1.003', '0.0564'),
    ('—', '—', '—', '32 000', '2.694', '0.1514'),
    ('—', '—', '—', '50 000', '0.255', '0.0143'),
], widths=[2.2, 3.0, 3.0, 2.2, 3.0, 3.0], aligns=[C, R, R, C, R, R])
para('|A|/√Q 的十八个值落在 0.211 至 2.694，中位 0.676；全相干应为 22.36。相差一个数量级以上，且中位数恰好是随机相位的量级。相干度中位 0.0380，而 1/√500 = 0.0447 —— 落在随机相位标度上，不是巧合。', before=4)
para('更硬的一条证据是随截断的走向。固定 x = 1000，把参与求和的零点数从 20 加到 500：')
caption('表 4　固定 x = 1000，随截断个数的漂移')
table([
    ('M（零点数）', 'T', '|A| / √Q', '|A| / L'),
    ('20', '77.15', '0.466', '0.0847'),
    ('40', '122.95', '0.559', '0.0767'),
    ('80', '201.27', '0.770', '0.0810'),
    ('160', '334.21', '0.461', '0.0378'),
    ('250', '470.77', '0.391', '0.0275'),
    ('350', '611.77', '0.174', '0.0110'),
    ('500', '811.18', '0.218', '0.0123'),
], widths=[4.0, 4.0, 4.0, 4.0], aligns=[C, R, R, R])
para('比值不升反降。真正的相干在加入更多项时应当上升（尾巴与头同相）；它下降，说明尾部继续与头部抵消，即相位在不同 γ 之间是分散的。', before=4)
para('结论：上一轮那条“+1 落在 f̂(ρ) 的相位上”的猜想不成立。')

heading('7　+1 在哪里：在极点上')
para('G = ψ − x 里的那个 +1 就是主项 x 的系数，来源是 s = 1 的极点；零点只贡献 O(√x) 的振荡。所以 +1 属于极点项，与零点相位无关。上一轮我写“+1 是 Q 的核”，这句也一并否掉：+1 是 ĝ(1) 的归一化值，不是零点上的核。')
para('平方之后它去哪了？它变成 |ĝ(1)|²，仍在极点上。这一点用常数就能写清：')
formula('Σ_ρ |f̂(ρ)|² = x · Σ_ρ 1/|ρ|² = c₀ x，　c₀ = 2 + γ_EM − log 4π', size=11)
para('因为 ρ 与 1 − ρ 共轭，1/(ρ(1−ρ)) = 1/|ρ|² = 1/(1/4 + γ²)，而 Σ_ρ 1/(ρ(1−ρ)) = 2 + γ_EM − log 4π 是标准恒等式。数：闭式 c₀ = 0.0461914179；截断到 500 个零点得 0.0438938，仍从下侧收敛。')
para('这个 c₀ 不是新面孔——它就是源稿 P.22 引用清单里 von Mangoldt 显式公式那一行写下的常数。于是“平方化”的账可以一行算完：')
caption('表 5　平方化的账（与主项 x 之比）')
table([
    ('量', '表达式', '与主项之比'),
    ('主项', 'x', '1'),
    ('零点平方和 Σ|f̂|²', 'c₀ x，c₀ = 0.0462', '0.0462'),
    ('|G|² 实测（中位）', '≈ 0.035 x', '0.035'),
    ('Cauchy–Schwarz 界（T = x）', 'N·c₀x，N ≈ (x/2π)log x', '≈ 0.0074 x log x'),
], widths=[5.4, 6.0, 4.4], aligns=[L, L, R])
para('第三行是实测，第四行是能拿到的最好界。第四行说明问题的性质：|A|² ≤ N c₀x，而 N 随截断增长。要 |A|² ≤ x^{1+ε}，需 N ≲ x^ε/c₀，即 T ≲ x^ε；而显式公式要达到精度需 T ≳ x。两个要求差一整个幂。T = x 时界为 |A| ≲ x√(log x)，比 √x 弱一个幂次。', before=4)
para('所以“平方化能否出东西”有一个精确回答：不能。它把目标从 √x 抬到 x，正好落到主项的量级上；这个比例与 ε 无关、与 x 无关，是常数 0.046。没有可挤的缝。')

heading('8　唯一不丢的平方化是自相关')
para('上面所有的“平方”都是把和整体平方，丢的是 √N。Weil 的做法不是这个。取 h = g ⋆ g̃，则')
formula('ĥ(ρ) = ĝ(ρ) · conj(ĝ(ρ)) = |ĝ(ρ)|² ≥ 0', size=11)
para('每一项单独非负，于是 1/2 · Σ_ρ ĥ(ρ) 与显式公式的算术侧是一个恒等式，不是不等式，不丢任何 √N。再用“取特定的 g 迫使矛盾”来定零点位置——这是定位，不是估计。')
para('这正是 P.20 说的 steps 4/6：“positivity W(f) ≥ 0 … obtained from a determinant”。行列式给的是逐项符号，不是平方和。而 42 号已证：这套装置里的行列式不等式在 T*T = λI 处间隙为零，其余为正，它是 AM–GM 的化身，只会给 ≤。')
para('于是断点的位置可以一句话说清：想从行列式拿到逐项符号，行列式只肯给 ≤；退回去用 Landau 的一次型上界，宽度只有 c/log。两头都不通，作者选了后者，写进了 P.20。')

heading('9　判词与未核')
para('判词三句。')
para('一，归档里没有 steps 4/6 的实体，因为归档的 RH 终点不是 RH，是零自由区 c/log 加 PNT。二次正性存在（Fejér），落点仍是排除。', indent=True)
para('二，平方化在一个具体的和上被判死：Σ_ρ|f̂(ρ)|² = c₀x，c₀ = 2 + γ − log 4π ≈ 0.0462，与主项同阶；Cauchy–Schwarz 再丢一个幂。', indent=True)
para('三，+1 是极点项，不是相位项。唯一不丢的平方化是自相关 h = g ⋆ g̃，这正是行列式想做的事，而它只给 ≤。上一轮那条猜想撤销。', indent=True)
para('对 46 号 §5 的补注（不是撤回）：原文“Alpöge 的装置是一次型，它不可能是 Weil 正性的实现”应改为“最终形态是一次型；作者曾以行列式求 Weil 正性（steps 4、6），后替换为 Landau 型”。46 号“+1 是主项系数”仍成立，但机制要写对：它在极点上，不在零点相位上。')
para('未核四项，明确标出。')
para('一，归档只按文件名与 Statement 抽样定位，未逐文件通读。Formalism 下 18273 个文件，不排除别处另有二次型模块。', indent=True)
para('二，c₀ 的闭式用的是标准恒等式，未在 Lean 中核；数值只到 N = 500，截断值 0.04389 与闭式仍差 0.0023。', indent=True)
para('三，表 2 的恒等式受截断限制，x > 5×10⁴ 未做；x = 5 500 与 2×10⁴ 两处离群（8.70、−8.05）未逐因拆开。', indent=True)
para('四，“Alpöge 的格构造能否承担自相关”完全未做。这是下一步唯一的实质问题：在那套 M、T 的框架里是否存在自伴算子使 T*T 的作用等价于取自相关；42 号已证 T*T = λI 时间隙为零，反过来可问——间隙非零的构型是否正好对应 T*T 不对称，从而不能充当自相关。', indent=True)
para('支撑材料：_probe_47_phase.py（探针）、_probe_47_phase.json（原始数据）、_probe_47_gammas.json（零点缓存）、_probe_47_phase.png（图 1）。')

figure(FIG, 15.0)
caption('图 1　左：Σ 1/|ρ|² 随零点数的收敛与闭式 0.046192；右：十八个 x 上的相位比与相干度，红线为随机相位基准 1', keep=False)

doc.save(OUT)
print('saved', OUT)