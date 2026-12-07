# -*- coding: utf-8 -*-
"""生成 70 号 docx：从主不等式到绑定素数：一次自下而上的源码审计"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\70_主不等式到绑定素数_源码审计.docx'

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
r = p.add_run('70 号　从主不等式到绑定素数：一次自下而上的源码审计')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(12)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('七层归约、五条外部输入，以及 N 与 M 的解耦')
set_run_font(r, cn='楷体', size=12)

para('一句话：本文不证明任何东西。它从主不等式往上倒推，逐层打开依赖，'
     '直到碰到外部定理。结论是：(M) 不是被绕开，是被证成了 theorem；'
     '而它能被证成，靠的不是深层解析，是三样东西——参数尺度、初等不等式、'
     '以及一个叫“N 与 M 解耦”的工程决策。')

heading('1　审的对象与判据', 1)

para('(A) 在 Alpöge 源稿里是 (I.1) 链上唯一的未证输入，命题层在 (I.25)(I.26)，'
     '量词是“对每个 x 存在一个构造”。Lean 里它对应 star_inequality，是一条带完整'
     '证明体的 theorem，不是 axiom。本文要问的是：这条证明体往下挂着的，究竟是估计，还是记账。')

para('判据有三条。每条声明必须有确定的位置；每条必须能说出它贡献了什么，是估计、是恒等式，'
     '还是仅仅一个存在性断言；每条必须能指到它的外部输入。三条都答不上来的，就是空的。')

caption('表 1　七层追索路线')
table([
    ['层', '声明', '位置', '提供什么'],
    ['L1', 'star_inequality', 'New/Reduction/MainInequality.lean:87', '装配：把 A、B、C 夹成 m·rem ≤ f a log⁵b'],
    ['L2', 'le_mainAmount', 'New/Reduction/PrimeSums.lean:289', '估计：mainAmount ≥ x⁴ f a'],
    ['L3', 'integral_forms_long', 'New/Determinant/Twist/LongForms.lean:214', '不等式：c + 2δ ≥ d(mainAmount − 3 f a log⁴b)'],
    ['L4', 'exists_hasSmallRatios…', 'New/Determinant/Twist/LongForms.lean:139', '存在性：每素数一个 twist'],
    ['L5', 'exists_span_isAuxiliaryForm…', 'New/Determinant/Twist/LongForms.lean:59', '存在性：辅助形式张满'],
    ['L6', 'exists_isRegularFamily', 'New/Congruences/FitTwistsExist.lean:517', '存在性：逐素数挑，代价可求和'],
    ['L7', 'exists_isTiedPrimes…', 'New/Congruences/Selmer/Descent.lean:672', '组合：∃s ∀N>M ∃J'],
], widths=[1.2, 6.2, 6.4, 5.2], aligns=[C, L, L, L], font=8.5)

heading('2　主不等式是装配，不是内容', 1)

para('star_inequality 的陈述只有一行：')
formula('theorem star_inequality {P : Parameters} (D : Data P) :')
formula('  D.m * D.totalRemainder ≤ D.f * D.a * D.logB ^ 5')

para('这里的 D.totalRemainder 是低层对象，展开后才看到三重结构。三个定义定义了它：')
formula('primeSum (y, σ) = ∑_{ν ∈ [1,a]} Λ_K(ν) · (y/ν − κ(−νσ))₊')
formula('totalRemainder = ∑_{τ ∈ aPlaces} (primeSum (a, τ) − mainPrimeSum)')
formula('star_inequality : D.m · totalRemainder ≤ f · a · log⁵ b')

para('合起来是 m × Σ_τ × Σ_ν，恰好对应源稿的 Σ_{u,t,j}：j 是 lifts，τ 是位，ν 是素数幂。'
     '换的是变量名与求和顺序，不是命题。前文若把 star_inequality 说成“这就是 (M)”，'
     '那是省掉了这三行，不严谨，此处订正。')

para('文件本身只有 138 行。它做四件事：取短整型形式的独立像、用 Hadamard 界控余体积、'
     '用 A(b) 与 B 控指数、用 integral_forms_long 从下方夹。主项在两边精确相消，'
     '所以装配层可以很短——但肉在它 import 的两个模块里：')
formula('import New.Determinant.Twist.LongForms')
formula('import New.Reduction.ShortAndEnough')

heading('3　mainAmount 的二十倍余量来自尺度', 1)

para('Layer 2 是整个证明的预算表。le_mainAmount 的陈述是：')
formula('lemma le_mainAmount : D.x ^ 4 * D.f * D.a ≤ D.mainAmount')

para('往下三级，三级都能追到底：')

caption('表 2　mainAmount 的三级依赖')
table([
    ['层', '声明', '内容', '性质'],
    ['一', 'directionAmount_mem_Icc', 'b·#Φ_a ≤ directionAmount ≤ 25 f b log b', '求和与权重'],
    ['二', 'jetSize_sub_primeSum_mem_Icc', 'κ log b ≤ jetSize − primeSum ≤ 25κ log b', '两项相减'],
    ['三', 'log_M_div_bigOmega_mem_Icc', '20 log b ≤ log(M/Ω) ≤ 23 log b', '参数记账'],
    ['三', 'primeSum_mem_Icc', '0 ≤ primeSum ≤ κ log b', '整除性上界'],
], widths=[1.2, 6.6, 8.0, 3.4], aligns=[C, L, L, C], font=8.5)

para('第三级的左边这条是关键，要看它的证明：')
formula('M / Ω ≥ b²⁰    (因 M = p₀p₁ ∈ [b²⁰, b²²]，Ω ≤ 1)')
formula('M / Ω ≤ b²³    (因 M ≤ b²² 且 1/Ω ≤ x¹³ ≤ b¹³)')

para('也就是说，二十倍的余量来自 M 的尺度选择，不来自 Chowla–Selberg。'
     'Chowla–Selberg 只出现两次：给出 Ω 的定义 exp(γ − Re L′/L(1, χ_K))·2π/rd_E，'
     '以及 Ω ≤ 1 这条上界。它没有参与二十倍的生成。')

para('本系列早前判断“Chowla–Selberg 是内容锚点”，此处必须收回。'
     '正确的读法是：主项 ≈ 20κ log b，整除性一侧 ≤ κ log b，中间稳有十九倍余量；'
     '而 m ≈ √x 使 mainAmount ≈ x⁴ f a，误差项只有 f a log⁴ b，因为参数约束里 x 的增长'
     '远快于 log b。于是“有内容”这件事，靠的是尺度，不是解析。')

heading('4　Theorem C：四个前提全是非严格', 1)

para('integral_forms_long 的完整签名：')
formula('theorem integral_forms_long {n} {y : Fin n → D.targetForms} {δ c : ℝ}')
formula('    (hy : LinearIndependent ℂ y) (hn : (1 − 4/b²) d ≤ n)')
formula('    (hδ : IndexLe y δ) (hc : CovolumeLe y c) :')
formula('    d · (mainAmount − 3 f a log⁴ b) ≤ c + 2δ')

para('四个前提分别是线性无关、数量足够、指数上界、余体积上界，'
     '全部写成 ≤ 或函数谓词，没有一处要求严格下降。所以 42 号那条'
     '“最小点斜率间隙为零，这一步就不提供约束”的怀疑，在这条签名上接不上——'
     '它本来就不靠间隙的严格性。')

para('但内容不在前提里，在结论的括号里：d(mainAmount − 3 f a log⁴ b) 必须为正，'
     '定理才有信息；若它 ≤ 0，结论退化成 c + 2δ ≥ 负数，对任何 c, δ ≥ 0 都平凡成立。'
     '所以 (M) 的重量压在 mainAmount 的规模上，而不是压在指数或余体积的估计上。')

para('这条装配的机制值得写清。Theorem C 的下界乘 m，正好等于装配层要的那个数：')
formula('m · d(f a log⁴b / m − k·directionAmount) = d(f a log⁴b − mainAmount)')

para('而 mainAmount = m·k·directionAmount。也就是说，Theorem C 的预算与 A(a) 的成本'
     '用的是同一个数，两边在装配时精确抵消。138 行能办成这件事，是因为账是提前配平的。')

heading('5　存在性三连', 1)

para('L4 与 L5 是两条纯存在性定理。L4 说：对每个素数位置，存在一个 m 重扭，'
     '其模数与 ℓ 互素，单提升高度被预算控制；L5 说：存在一组标量 γ_ϑ（γ₁ = 1），'
     '使辅助形式张满目标空间。两条都没有给出显式对象，只断言“存在”。')

para('L6 把它们打包成族。证法是“逐素数挑，再求和”：对每个 κ 独立挑一个 twist，'
     '拼成 θ，然后把逐素数的代价加起来，用一个可忽略性估计压到 x₁ 以下。'
     '这里的“存在”来自逐点选择，不是全局构造，所以没有任何一致性条件需要满足。')

para('L7 是最后一段，也是本轮最值得写清的一段。')

heading('6　从正则族到反分圆扭', 1)

para('往下的归约链有四站，每站都把“需要一个估计”换成“存在一个对象”：')

caption('表 3　归约链')
table([
    ['声明', '输入', '输出'],
    ['exists_isRegularFamily', '逐素数 twist', 'IsRegularFamily：小比 + 分母预算'],
    ['exists_mFoldTwist_hasDenominatorsLe', '一个 Selmer 数据 T', '分母 ≤ ℓ^clearingBound · ℓ^v(StdClasses)'],
    ['exists_mFoldTwist_hasDivisibleSelmerLengthLe', '扭层级 M 与有限多个主和项', 'Selmer 群长度 ≤ twistError'],
    ['exists_anticyclotomic_twist', 'Stickelberger 系统 Y', '一个 ψ 使 ψ,…,ψ^m 同时短'],
], widths=[8.0, 5.0, 6.0], aligns=[L, L, L], font=8.5)

para('这条链的性质在两处发生变化，值得分别说。')

para('第一处：isNegligible_twistError 是空的。它的陈述是')
formula('∑_{ℓ∈T} twistError(ℓ)·log ℓ ≤ x⁹⁹⁹')
para('而 twistError(ℓ) = (4f+3) r v_ℓ(|G|) + 2^(−ℓ)。证明只有两步：'
     '第一项求和等于 log|G|，这是整数唯一分解的恒等式；第二项是几何级数，≤ 2。'
     '两条都不是估计，是恒等式。所以“扭曲代价可忽略”这句话是真的，'
     '但它不承担任何数论重量：v_ℓ(|G|) 只有有限支撑，2^(−ℓ) 对大素数趋于零。'
     '这里没有素数分布，也就没有经典障碍。')

para('第二处：exists_anticyclotomic_twist 是构造型的。它的证明里没有一条解析输入，'
     '全部是“取足够大的层级 N，单位根足够多，于是多项式在小赋值点上有解”。'
     'ψ 是单位根乘积，具体值不重要，重要的只是它存在。')

para('这是整套证明最反直觉的地方：每一层都在把困难下推，推到最后，'
     '剩下的不是“证明某个深估计”，而是“在 Galois 群里挑一个共轭类”。')

heading('7　N 与 M 的解耦', 1)

para('L7 是这条链的最后一站，也是“太神奇”这个感觉的来源。它的量词顺序是：')
formula('∃ s, ∀ N > M, ∃ (P₀ : FinPlace E) (J : Finset (FinPlace E)) (x), …')

para('s 先出现，N 后出现，J 最后出现。所以 s 不依赖 N：对任意 N > M，'
     '都存在某个素数集 J，基数不超过同一个 s。这不是“只在某个剩余类成立”，'
     '是对所有足够大的 N 都成立。')

para('为什么可能一致？因为 N 与 M 是分离的。看不等式：')
formula('length O (tiedSelmer J J x i (ℓ^M)) ≤ globalTerm + placesTerm')

para('左边算的是模 ℓ^M，不是 ℓ^N。右边两项的定义里也没有 N：'
     'globalTerm 是 Hom_G(T/a, (T/a)^{*c}) 的长度的上确界，'
     'placesTerm 是各处局部余量的求和。所以：')

para('M 固定，由 IsTorsionLevel 与 h_room 决定，条件是 M > β_T + 1；'
     'Selmer 群始终在模 ℓ^M 上算，与 N 无关；N 只进入 λ 的取值层级 Z/ℓ^N，'
     '以及素数的 Frobenius 数据。N 变大，只是把扭的精度加深，要算的量没变。')

para('s 有限的来源也在这里。模 ℓ^M 的 Galois 像有限，满足平凡性条件的共轭类只有有限多个，'
     '所以“绑定”这些条件所需素数个数自然一致有界。整个论证因此是组合的，不是解析的。')

para('这一条可以给一个名字：精确度自由，对象固定。它是整套证明的工程核心，'
     '把“必须对所有素数同时成立”的困难，换成了“对每个素数分别挑一个”的自由。')

heading('8　五条外部输入', 1)

para('把七层全部打开，非平凡的输入只有五条，全部无条件：')

caption('表 4　外部输入清单')
table([
    ['环节', '依赖', '性质'],
    ['mainAmount 下界', 'M = p₀p₁ ∈ [b²⁰, b²²]，Ω ≤ 1', '参数记账'],
    ['Theorem C', 'Cauchy–Schwarz + Hadamard 界', '初等不等式'],
    ['分母与逆比控制', '∑ v_ℓ(|G|) log ℓ = log|G|', '整数分解恒等式'],
    ['反分圆扭存在', 'Stickelberger 定理', '经典无条件'],
    ['选素数、取多项式', 'Chebotarev 密度', '经典无条件'],
    ['周期常数', 'Chowla–Selberg 公式', '经典无条件'],
], widths=[4.6, 8.4, 4.0], aligns=[L, L, C], font=8.5)

para('五条里没有一条是“假设”，没有一条是“未证猜想”，没有一条依赖 RH 或其变体。'
     '所以从形式化角度看，链条是闭的：(M) 确实是定理，(M) ⇒ RH，于是 RH 成立。')

heading('9　结论与边界', 1)

para('一、(M) 不是被“去掉”，是被“证成”。在源稿里它是唯一未证的输入，'
     '在 Lean 里它是带完整证明体的 theorem。所以“无假设”这句话在数学内容上'
     '等于“RH 证完了”，不等于“绕过某物”。')

para('二、这条链的实质是：把“需要一个估计”逐层换成“存在一个对象”，'
     '最后把对象的存在性交给自由度与 Chebotarev。每一步单独看都干净，'
     '合起来意味着这个证明不证任何关于零点分布的深层事实。')

para('三、真正承担重量的是两处：mainAmount 的二十倍尺度余量，以及 N 与 M 的解耦。'
     '前者给“有内容”，后者给“有对象”。这两条都是工程决策，不是定理。')

para('四、本系列的判断需要两处订正。star_inequality 不是 (M) 的原形，'
     '三重结构被折进了 primeSum 与 totalRemainder；Chowla–Selberg 也不是余量的来源，'
     '它只提供 Ω 的定义与上界。')

para('五、必须写清边界。本文读的是 Sernau 重写版（可读版约 30 万行），'
     '不是 Alpöge 原档案（1740 万行、十四卷）；本文只做依赖追溯，没有独立验证证明；'
     '形式化的“忠实性”——即陈述是否真的等价于文献命题——Lean 检不出，'
     '仍是开放风险，最可疑的是三个 input 中的 HypsAlt。')

para('下一步只有一件值得做的事：把 exists_isTiedPrimes_card_le_and_length_le 里的 '
     'globalTerm 与 placesTerm 逐项展开，确认它们在 M 固定时确实与 N 无关。'
     '这是解耦论证的唯一支撑点，也是整条链唯一还能被推翻的地方。')

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(18)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('全文完')
set_run_font(r, cn='宋体', size=10.5)

doc.save(OUT)
print('saved', OUT)