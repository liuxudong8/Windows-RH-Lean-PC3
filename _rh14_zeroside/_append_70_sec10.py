# -*- coding: utf-8 -*-
"""在 70 号 docx 末尾追加第 10 章：逐点证据与统一预算"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\70_主不等式到绑定素数_源码审计.docx'

doc = Document(OUT)
L = WD_ALIGN_PARAGRAPH.LEFT
C = WD_ALIGN_PARAGRAPH.CENTER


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
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.0
            p.alignment = aligns[j] if aligns else C
            r = p.add_run(str(val))
            set_run_font(r, size=font, bold=(header and i == 0))
            if header and i == 0:
                shade(cell)
    return t


# 去掉末尾“全文完”，在其前插入第 10 章
last = doc.paragraphs[-1]
assert last.text.strip() == '全文完', 'last=%r' % last.text
last._element.getparent().remove(last._element)

heading('10　补章：逐点证据与统一预算——可和性作为桥', 1)

para('本章订正第 7 节末段的一句话。该段写“把必须对所有素数同时成立的困难，换成了对每个素数分别挑一个的自由”。'
     '这句话容易被读成量词被削弱，仿佛有一个素数成立就够了。它不是这个意思，'
     '但原表述确实没有把关键的那一层说清，需要用一节补上。')

heading('10.1　对立的不是量词，而是一致性', 2)

para('真正的对立面是 uniform 与 pointwise：是在所有素数处由一个统一常数同时压住，'
     '还是每个素数处各自有一个随素数变化的常数。前者是同时性，后者是逐点。'
     '第 7 节那句话想说的是后者，但它把“同时”与“分别”写成了量词的强弱，'
     '这会引导读者去找“哪个素数被漏掉了”——问题不在那里，一个素数也没有被漏掉。')

heading('10.2　定义层面要求同时，没有含糊', 2)

para('正则族的核心结构 HeightLe（New/Reduction/Lattices/Heights.lean:41–48）在给出 H、α、h 之后，'
     '最后一条是')

formula('∀ T ⊆ {素数}，T 有限：　α + ∑_{ℓ∈T} h_ℓ·log ℓ ≤ c')

para('这是对任意有限素数集求和、被同一个 c 压住。同一文件 :46 的另一条 ‖ι(H·y_ι)‖ ≤ ℓ^{h_ℓ} 才是逐点的。'
     '两条并列，缺一不可：只有逐点那条，c 无从控制；只有求和那条，局部赋值没有定义。')

para('同样的形状出现在分母侧。IsDenominatorBound（New/Determinant/Twist/FitTwists.lean:197–203）的第一条是')

formula('∀ T ⊆ {素数}，T 有限：　∑_{ℓ∈T} γ_ℓ ≤ denominatorBudget')

para('所以“任取一个 ℓ 论证”在结论层不成立：单个 ℓ 的界推不出上面两条中的任何一条。'
     '“同时”是定义里写死的，不是表述上的修辞。')

heading('10.3　证据确实是逐点的', 2)

para('exists_isRegularFamily（New/Congruences/FitTwistsExist.lean:517–535）的构造方式是 choose：'
     '先对每个 κ : PrimePadicIso 单独证一条存在性（:519–526），再把这族选择装成函数 θ。'
     '每个 κ 处拿到的界是')

formula('‖κ₂(p.ratio (τ.powTwist j) s)⁻¹‖ ≤ exp( twistError(ℓ,D)·log ℓ )，　ℓ = κ₁')

para('右侧常数随 ℓ 走，不是全局常数。这是“逐点”的确切含义：不是因为量词被削弱，'
     '而是因为每个 ℓ 拿到的界带着自己的 twistError(ℓ) = (4f+3)·r·v_ℓ(|G|) + 2^{−ℓ}。')

heading('10.4　桥是一行可和性', 2)

para('从逐点界升级到统一界，只靠 :529 那一行：')

formula('∀ T ⊆ {素数}，T 有限：　∑_{ℓ∈T} twistError(ℓ,D)·log ℓ ≤ x₁')

para('有了它，HeightLe.of_le 把逐点不等式批量转成统一高度界（:533），'
     '分母侧由 sum_clearingBound_add_padicValNat_le 同理（:534–535）。'
     '所以准确的表述是：证据逐点，结论统一，中间那座桥是可和性。'
     '既不是“只取一个素数”，也不是“量词被削弱”。')

heading('10.5　三条和界，全部与素数分布无关', 2)

para('把可和性的证明摊开，只有三条，而且没有一条依赖素数在算术级数中的分布：')

caption('表 5　统一预算的三条来源')
table([
    ['来源', '陈述', '性质'],
    ['整数唯一分解', '∑_{ℓ∈T} v_ℓ(N)·log ℓ ≤ log N', '对任意有限 T，等号级别'],
    ['几何级数', '∑_{ℓ∈T} 2^{−ℓ}·log ℓ ≤ 2', '全收敛，任意子集自动被总和压住'],
    ['局部亏损常数', '∑ localDefectBound(ℓ)·log ℓ ≤ 4·10⁶ e¹⁸⁰·(f·(m/k)·b·log B)', '常数与 T 无关'],
], widths=[3.2, 8.2, 4.6], aligns=[L, L, L], font=8.5)

para('第一条是 twistError 里 v_ℓ(|G|) 那一路的直接来源（:180–184）；第二条管 2^{−ℓ} 那一路（:184）。'
     '两条合起来给出 ∑ twistError·log ℓ ≤ (4f+3)·r·log|G| + 2，再经 le_of_hasLogBound 折进 x⁹⁹⁹。')

para('分母侧走的是 sum_clearingBound_add_padicValNat_le（:232–255）：把 localDefectBound、twistError、'
     'denominatorError、v_ℓ(|G|)、v_ℓ(#StdClasses) 五路和同时压进 denominatorBudget = errorUnit/(mk)，'
     '五路分别由 :250–254 引的五条引理控制，形状与表 5 完全同构。')

para('这里有一个值得记住的结构事实：需求是“任意有限子集的和被同一常数压住”，'
     '供应它的却是“全和收敛”或“分解恒等式”。前者是分析事实，后者是代数事实，'
     '两者都不需要均匀性估计。这就是统一性代价为零的全部原因。')

heading('10.6　对照：若换成真正的一致估计', 2)

para('作为对照，假设这条链需要的是“每个 ℓ 处的局部量都 ≤ 一个与 ℓ 无关的常数 C”。'
     '那就必须控制素数的分布，Chebotarev 或算术级数上的素数定理会进入假设清单，条件性随之进入。'
     '实际证明没有走这条路：它要的是和的收敛，不是逐项的一致有界。')

para('这也解释了为什么第 8 节的五条外部输入里没有“素数分布的一致性”这一条——'
     '它被换成了整数分解恒等式与几何级数，两者都无条件。')

heading('10.7　残余风险的位置', 2)

para('既然相容性要求存在且已满足，风险就不在“跨 ℓ 一致性”上。需要看的是统一常数折算成 x^C 的那一步，'
     '即反复出现的 D.le_of_hasLogBound。这条链上唯一借用外部数论的换算只有一处：')

formula('log h_E ≤ x³⁰　（New/Reduction/Data/Sizes.lean:161）')

para('其依据是 classNumber_le（Lib/General/NumberTheory/SUnitsAndClassNumber.lean:246）：'
     'h_F ≤ (2ⁿ·|disc F|)^{n+1}，Minkowski 型、显式、无条件。不是 GRH，'
     '也不是 Brauer–Siegel 的渐近形式——后者只给 log h 的渐近，给不出显式常数；'
     '前者给的是上界，方向正好。')

para('判词：从跨 ℓ 一致性这个角度看，这条链是干净的。可和性给统一预算，Minkowski 给常数折算，'
     '两处都不含条件性假设。')

heading('10.8　留白', 2)

para('一、本章只核对了 IsRegularFamily 及其代价归约的前两级，没有逐条验证 :250–254 引用的五条引理内部的常数换算。'
     '其中 localDefectBound 那一路的常数 4·10⁶ e¹⁸⁰ 是全链最大的显式常数，来源未查。')

para('二、Data 的尺度分层（x、x₁、b、logB 之间的一整套不等式，例如 a/x₁ ∈ [x⁹⁹⁹, b/x⁹⁹⁹]，Sizes.lean:182）'
     '是参数选择的自由度，由 Existence.lean 构造，不是数学假设。本章没有验证该构造对所有参数都成功；'
     '若某处失败，前九节与本章的无条件结论都要跟着收窄。')

para('三、第 7 节末段的原句不再单独成立，应以 10.1 与 10.4 的表述为准。'
     '前九节正文未改，以免破坏已交付版本的稳定性。')

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(18)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('全文完')
set_run_font(r, cn='宋体', size=10.5)

doc.save(OUT)
print('saved', OUT)