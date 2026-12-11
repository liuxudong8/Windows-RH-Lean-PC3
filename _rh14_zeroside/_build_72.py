# -*- coding: utf-8 -*-
"""生成 72 号 docx：RH 线的结案审计——三条链、常数链、素数窗口"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\72_RH线结案_三条链审计.docx'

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
r = p.add_run('72 号　RH 线的结案审计：三条链、常数链、素数窗口')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(12)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('从 Main.lean 到 New.grh，以及我们查不到的地方')
set_run_font(r, cn='楷体', size=12)

para('一句话：Sernau 版在 Lean 类型论内形式闭合——0 axiom、0 sorry、无外部 Hypothesis，量词干净。我们抽查的三条链（New.grh、star_inequality、素数窗口）全部自洽，常数链只需 log b ≥ 89 就被尺度吞掉。但这不等于“证明对了”：约 30 万行源码只读了不到 1%，Theorem A/B/C 的证明体一行未读，独立的 kernel 重编译没有做。本文的定性是：形式上闭合，数学实质未验证完，RH 线就此结案。')

heading('1　结论先行', 1)

para('“对”要分三层，不能混。第一层，Lean 类型论内可推导：这一层是确定的。审计论文在 175,187 个文件的 Alpöge 原档上跑过 #print axioms，五个主定理只依赖 propext、Classical.choice、Quot.sound；Sernau 重写版 0 axiom、0 sorry。第二层，我们查过的部分：New.grh 的证明头只调用一个判据和一条单侧界，star_inequality 的常数链能逐项对上，素数窗口不依赖 Linnik。第三层，全貌：没查。')

para('能把话说到什么程度，取决于第三层做到哪。我们做到的是第二层。所以本文的结论不是“RH 被证明”，是“RH 的证明链在我们能查的范围内没有缺口，剩下的部分超出我们的验证能力”。')

para('这条判断有代价，也有收益。代价是：不能把“Sernau 证了 RH”当成既成事实写进方法论。收益是：我们确认了这条链不是空转——抽查到的 three 个位置都有实质不等式，和 Alpöge 原档被指出的 anyGeometry = True 不是一回事。')

heading('2　顶层链条', 1)

para('五个主定理全归到一个 New.grh。src/Main.lean 第 5 行：')

formula('theorem riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh')

para('riemannZeta_eq_zero_re、LFunction_ne_zero_of_half_lt_re、LFunction_eq_zero_re、LFunction_eq_zero_re_of_isPrimitive 四个都是 New.grh 的推论。真正被证明的只有 New.grh，位置在 New/Reduction/OneSidedBound.lean 第 239 行：')

formula('theorem grh : DirichletLNonvanishingRightOfHalf := by intro q _ χ ρ hρ h_pole')

para('量词：对每个模 q、每个特征 χ、每个 ρ ≠ 1 且 Re ρ > 1/2，L(ρ, χ) ≠ 0。零假设、零参数。')

para('证明头三步。取 β 满足 1/2 < β < Re ρ；构造 d₀ + 1 = 9240q、q₀ = 18480q；对每个素数 d ≡ d₀ (mod q₀) 用 eventually_primeRemainder_le_rpow 得到余项界 R_{q₀}(x) ≤ x^{β−1}，再交给 LFunction_ne_zero_of_primeRemainder_le 收口。')

caption('表 1　三条链的声明与量词')
table([
    ['位置', '定理', '量词', '证明头依赖'],
    ['Main.lean:5', 'riemannHypothesis', '零参数、零假设', 'New.zeta_zeros_on_line New.grh'],
    ['OneSidedBound.lean:239', 'New.grh', '∀q ∀χ ∀ρ>1/2, ρ≠1 → L≠0', '单侧界 + Criterion'],
    ['Criterion.lean:37', 'LFunction_ne_zero_of_primeRemainder_le', '∀d≡d₀ ∀ᶠx 界 → ∀ψ ∀ρ>β L≠0', 'Landau + 二次扭'],
    ['MainInequality.lean:87', 'star_inequality', '∀P ∀D', 'Theorem A/B/C + Hadamard'],
    ['PrimeNumberTheorem.lean:217', 'eventually_abs_primeRemainder_le', '∀d≠2 ∀q ∀B ∀ᶠy', 'Tauberian on logDerivMean'],
    ['Existence.lean:898', 'eventually_exists_data', '∀P ∀ε ∀ᶠx ∃D', 'isLargeScale + prime_modEq'],
], widths=[4.4, 5.2, 4.6, 4.2], aligns=[L, L, L, L], font=8.0)

heading('3　常数链', 1)

para('star_inequality 的证明体在 MainInequality.lean 第 87 到 156 行。三个中间量是：')

formula('loss = f · a · log⁴b，   errorUnit = f · a · log³b，   indexPerDim = 10 · log(1 + 2b²) · errorUnit')

para('收尾的 err 是 4·loss + 2·indexPerDim。代入后：')

formula('2·err = 8 f a log⁴b + 40 f a log³b log(1 + 2b²) ≤ f a log⁵b。')

para('除以 f a log³b，条件变成')

formula('8 log b + 40 log(1 + 2b²) ≤ log²b。')

para('而 log(1 + 2b²) ≤ 2 log b + log 3，左边至多 88 log b + 44。所以只要 log b ≥ 89 就够。尺度不等式给出的 log b 远超此值。')

caption('表 2　常数链的每一项')
table([
    ['项', '表达式', '去向'],
    ['loss', 'f a log⁴b', 'A(a) 的尺寸误差、C 的 3 倍下界'],
    ['errorUnit', 'f a log³b', 'A(b) 的指标误差、indexPerDim'],
    ['indexPerDim', '10 log(1+2b²) f a log³b', 'err 的第二项'],
    ['err', '4 loss + 2 indexPerDim', '被 2·err 收口'],
    ['2 err', '8 f a log⁴b + 40 f a log³b log(1+2b²)', '≤ f a log⁵b'],
    ['判据', '88 log b + 44 ≤ log²b', 'log b ≥ 89'],
], widths=[2.4, 8.6, 6.0], aligns=[L, L, L], font=8.5)

para('Theorem A/B/C 各自的损失如下，全部由 D.le_of_hasLogBound 判定：')

caption('表 3　Theorem A/B/C 的损失')
table([
    ['定理', '位置', '损失'],
    ['A(a) 尺寸', 'ShortAndEnough.lean:254', 'x⁹⁹ + 4 errorUnit + 2b ≤ f a log⁴b'],
    ['A(b) 指标', 'ShortAndEnough.lean:373', '#t · dim src · 2 errorUnit'],
    ['B 计数', 'ShortAndEnough.lean:448', '5 targetDim log(1+2b²)，填充缺 4/b²'],
    ['C 下界', 'LongForms.lean:214', '3 loss = 3 f a log⁴b'],
], widths=[2.6, 5.4, 9.0], aligns=[L, L, L], font=8.5)

para('判定的机制是一个默认参数，Magnitudes.lean 第 390 行：')

formula('grind (splits := 99) [D.scale_inequalities]')

para('scale_inequalities 共五条：10¹² C_P ≤ log log b；100 log b ≤ log x；10⁶ log x ≤ log x₁；10⁶ log x₁ ≤ log b；6 log x₁ ≤ log b。最后一条是后补的，专门吞掉 log x₁ 因子。')

para('依赖 P 的常数全部集中在 constantBound：')

formula('C_P = vacuumBoundConst + (2d + 6) + (q₀ + |chowlaSelbergConst d| + Σ_w |log‖Φ′(w)‖|)。')

para('Sernau 不给这些常数的显式值，也不需要。10¹² C_P ≤ log log b 一次性压过所有 P 依赖项，代价是 b ≥ exp(exp(10¹² C_P))，双指数大。存在性上由 eventually_exists_data 保证，但 effective 常数完全不可计算。70 号第 10 章问的“4·10⁶ e¹⁸⁰ 从哪来”，答案不是“没查到”，是“设计上就不需要查”。')

heading('4　素数窗口', 1)

para('exists_prime_modEq_one_log_mem 在 Lib/Analytic/Primes.lean 第 389 行。声明：')

formula('∀M (4∣M) ∀A ∀ᶠW ∀k>1, M^k ≤ W^A → ∀U ∈ [W, W^A], ∃p 素数, p ≡ 1 (mod M^k), log p ∈ [U, U+W]。')

para('这不是 Linnik。Linnik 给的是最小素数 p ≡ a (mod q) 满足 p ≪ q^L，L 是绝对常数；这里要的是窗口 [U, U+W] 里有素数，窗口 W = X²，模数 q = M^k ≤ W^A = X^{2A}。窗口宽度 W = q^{2/A}，当 A 大时比 q^L 窄，但陈述形式不同。')

para('也不是标准的 Siegel–Walfisz。S–W 的适用范围是 q ≤ (log x)^B；这里 q ≤ W^A = X^{2A}，是 x 的多项式次方，远超 (log x)^B。')

para('实际用的是三件事。第一，de la Vallée Poussin 型零点自由区：ZeroFreeRegion.lean 第 163 行，在 Re s ≥ 1 − l⁻²⁵、N ≤ e^l 上 L 无零点，对数导数 ≤ 2l²⁵，l = (A+1) log X。第二，Deuring–Heilbronn 型异常零点排除：实特征 χ² = 1 时要求 |regularL χ z| ≥ 1/l。第三，Newman 围道法：反证若窗口无素数，则 G(z) 在 ‖z‖ = 1/X 上 ≤ 3U，但在 0 处等于 e^{X/4−2}/φ(q)，矛盾。关键不等式是')

formula('3U φ(q) ≤ 3X^{2A} · X^{2A} = 3X^{4A} < e^{X/4−2}。')

para('q ≤ X^{2A} 只用来让 φ(q) 被 X^{2A} 压住，U ≤ X^{2A} 同理，然后 e^{X/4} 吞掉 X^{4A}。这条引理没有暗用外部定理，是从零点自由区自己推出来的。')

heading('5　我们没查的地方', 1)

para('这一节是清单，不是免责声明。')

para('覆盖率：grh/src 约 30 万行，我们逐段读过的不到 1%。New.grh 的证明体读了，star_inequality 的证明体读了，素数窗口的证明体读了；其余的只看了模块文档。')

para('Theorem A/B/C 的证明体：New/Spanning 下 100 个文件、New/UpperBound 下 60 个文件，一行没读。这些是 SpanningTheorem、SecondMoment、Bessel 帧、ElementaryDivisors、Seesaw 的具体论证。常数链能对上，是因为最外层的 err 表达式能算；里面 5 倍、x⁹⁹ 的来源没独立核对。')

para('trivially true predicate：Alpöge 原档的 anyGeometry 是常数谓词 True，审计论文确认 geoOf 没被到达。Sernau 版是重写，路线不同（Voronoi–Stickelberger–Kolyvagin），但有没有同类问题，没排查。')

para('独立重编译：没做。只有审计论文对原档的转述，Sernau 版没编译过一遍。')

heading('6　和 Alpöge 原档的区别', 1)

para('原档的问题不是逻辑漏洞，是数学意义。Schiller 的审计说得很清楚：anyGeometry = True，几何证书是平凡构造，recursor 没被到达；但定理在 Lean 里仍可推导，因为平凡谓词不妨碍推导。这两件事被批评者混为一谈，审计只回答了逻辑那一半。')

para('Sernau 版值得写一段，是因为它抽查到的位置不是空转。star_inequality 的 enough_forms 给的是真计数 #t · dim src ≤ 5 targetDim log(1+2b²)，integral_forms_long 给的是真下界 targetDim(mainAmount − 3 loss) ≤ c + 2δ。这些不等式不是 definitional equality，也不是 True。')

para('但这只覆盖了三条链。Sernau 版其余部分有没有把某处换成平凡谓词，我们不知道。所以这段的结论只能是：抽查到的部分是实质数学，全貌未验证。')

heading('7　定性', 1)

para('形式层面：闭合。Sernau 版 0 axiom、0 sorry、无外部 Hypothesis，量词干净，常数链自洽，素数窗口不依赖 Linnik。这比 Alpöge 原档强，原档有 anyGeometry = True。')

para('数学实质：抽查到的三条链是真数学；Theorem A/B/C 的内部论证未读；全貌未验证。')

para('结论：RH 线结案。不是“RH 证完了”，是“我们能查的部分没有缺口，继续查的边际收益归零”。再往下不是数学问题，是读完 30 万行和重编译一遍的工程问题。')

heading('8　下一步', 1)

para('转 BSD。方向不是继续“验证 #Ш 的大小”，是“弱 BSD 反向的结构”。具体靶子是 43a1 的 rank 1 反向：用 Gross–Zagier 的显式比例')

formula('L′(1) = ĥ(P) · #Ш · ∏c_p / #E(Q)²_tors，')

para('把 K = 5.452729672681734385570722785283479964413、L′(1) = 0.3435239746184782306、ĥ(P) = 0.06281650708748764927、∏c_p、#Ш 全部重算一遍，核对比例是否与 #Ш 和 Tamagawa 因子独立。这是可算、可证伪、且不依赖 BSD 猜想的。73 号从这条开始。')

doc.save(OUT)
print('saved', OUT)
print('paras', len(doc.paragraphs), 'tables', len(doc.tables))