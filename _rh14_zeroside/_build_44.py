# -*- coding: utf-8 -*-
"""生成 44 号 docx（第二版）：(M) 的临界指数——从 RH 倒推，已按原 PDF 核对"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\44_(M)的临界指数.docx'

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


def caption(text, before=4, after=3):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = 1.0
    pf.keep_with_next = True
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


def table(rows, widths=None, header=True, aligns=None):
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
            set_run_font(r, cn='宋体', size=10.5, bold=(i == 0))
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
r = p.add_run('44 号　(M) 的临界指数：从 RH 倒推')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('一条公式 c = κ/(1+κ)，一个临界值 c₀ = 1/2，一个 AM–GM 的强制')
set_run_font(r, cn='楷体', size=12)

para('一句话：把 (M) 的预算写成 x^{c}，全链能推出的只有“无 Re s > c 的零点”，于是 RH 当且仅当 c ≤ 1/2。而 c 在这条构型里有一个内禀下界：预算括号含 x/m 与 m 两项，其和恒 ≥ 2√x，故任何取 m 都有 c ≥ 1/2。可行域因此收缩成一点 c = 1/2，取等的唯一条件是 m = √x——恰好是源稿的取法。临界指数不是调参调出来的，是被 max 不等式钉住的。')

heading('1　问题：倒推，不是下推')
para('此前四十三篇都在 (M) 的内部做显微：交错条件 (d)、(E1)(E2)、(II.44) 的间隙、散布与间隙的取值域。这些都不回答一个问题——(M) 到底需要多强。本轮不问 (M) 怎么证，只问从 RH 往回推，它的误差预算必须落在什么量级。(M) 是唯一未证的输入，所以这个量级唯一决定整条策略的生死。全部公式已回原 PDF 逐字核对（印刷页 14、15、21–22），本版取代上一版的读数。')

heading('2　链、量词与 (M) 的原文')
para('源稿 184 行给的链是三段并列，不是一条直推：')
formula('(M), B, C  →  Estimate A  →  G(x) ≤ x^{1/2+ε}（长区间）  →  RH　　(I.1)', size=11)
para('Estimate B 与 C 均标 “proved”，各由三到四条引用定理；未证的只有 (M)。量词也对：(M) 对 x ≥ x₀(ε) 断言，构造随 x 变，即 ∀x ∃构造。')
para('(M) 的原文（印刷页 14 方框）是：')
formula('(1/n) Σ_{u∈H} Σ_{t∈T} Σ_{j=1}^m (P_{u,t,j} − M_{u,t,j})  ≤  ℰ ,　　ℰ/B ≤ x^{Cε}( x/m + xm/k + m + k/n² )', size=11)
para('三点必须记牢，它们决定了后面的每一步：')
para('一，求和号里没有绝对值，是符号均值——P 的正部已经在 (I.25) 的定义里取过了。所以 (M) 封的是纯上方。', indent=True)
para('二，右端是**乘积**不是和：外层 x^{Cε} 乘整个括号，括号里是四项。这一点被我们此前的 txt 副本吞掉了，正是第 7 节要订正的第一条。', indent=True)
para('三，括号里的第三项是 m 本身，不是 x 的幂；第二项是 x·m/k，不是 x^m/k。', indent=True)
para('参数在同一页给出：m = x^{1/2+O(ε)}，k = x^{9/2+O(ε)}，x^{2+8ε} ≤ n ≤ 2x^{2+8ε}，|T2|/n = δ ≥ x^{−ε}，|T|/n ≥ (1/2)x^{−ε/8}。')

heading('3　指数账')
caption('表 1　从 (M) 到 RH 的五个环节与各自的指数')
table([
    ('环节', '语句（印刷页）', '指数'),
    ('输入 (M)', '符号均值 ≤ ℰ，ℰ/B ≤ x^{Cε}(x/m + xm/k + m + k/n²)（14）', 'c'),
    ('构造参数', 'm = x^{1/2+O(ε)}，k = x^{9/2+O(ε)}，n ≈ x^{2+8ε}（14）', '—'),
    ('Estimate A', 'R_{q,d}(x) ≤ x^{Cε}(x/m + xm/k + m + k/n²) ≤ x^{1/2+C′ε}（15）', '1/2'),
    ('Estimate B', '三支扭结 G_χ(x) ≤ x^{1/2+ε}，χ = χ_q, χ_d, χ_qχ_d（15）', '1/2'),
    ('Estimate C', '4n 个特征 G_χ(y) ≤ y·e^{−κx^{ε/8}}，y ≥ x^{ε/3}/3（15）', '0'),
    ('终点', 'G_ψ 之界 ⇒ 无 Re > θ 的零点；κ = 1 时 θ = 1/2（21–22）', 'θ'),
], widths=[3.0, 10.4, 2.4], aligns=[L, L, C])
para('链条的算式只有一句：R_{q,d} = G + G_{χ_q} − G_{χ_d} − G_{χ_qχ_d}（I.29），G 的系数是 +1，所以 R_{q,d} 的上界减去三支扭结的上界（Estimate B）就是 G 的上界。Estimate C 供超大尺度那些格子，贡献是超多项式级的可忽略量。', before=4)

heading('4　c₀ = 1/2 是强制值')
caption('表 2　四个预算项在源稿参数下的指数')
table([
    ('项', '代入', '指数', '富余'),
    ('x/m', 'm = x^{1/2}', '1/2', '0'),
    ('m', '—', '1/2', '0'),
    ('k/n²', 'k = x^{9/2}，n ≈ x^{2+8ε}', '1/2 − 16ε', '16ε'),
    ('xm/k', 'x·x^{1/2} / x^{9/2}', '−3', '3.5 个幂次'),
], widths=[2.6, 7.4, 4.0, 2.6], aligns=[L, L, C, C])
para('关键是括号里前两项的乘积固定：', before=4)
formula('(x/m) · m = x　⇒　x/m + m ≥ 2√x ,　等号当且仅当 m = √x', size=11)
para('这就是 AM–GM 的 max 形式：两项之积恒定，几何平均被钉在 √x，于是两项里至少有一个 ≥ √x。换句话说，')
para('任何选择 m 都无法让这个预算小于 √x。取 m = √x 不是因为巧妙，是因为它是唯一让两项同时落到 1/2 的点，把损耗全部集中成常数 2，而常数 2 被 x^{Cε} 吸收。取 m 偏大，x/m 变小而 m 变大；取 m 偏小，反过来——两头都掉不出去。')
para('另两项是这个平衡的副产品：k 由 k/n² ≤ x^{1/2} 定，即 k ≤ n²√x，而 n 由密度条件（δ ≥ x^{−ε}、|T|/n ≥ (1/2)x^{−ε/8}）定在 x²，故 k = x^{9/2}；此时 xm/k = x^{3/2−9/2} = x^{−3}，白送 3.5 个幂次。第四项从来不是瓶颈。')
para('于是可行域收缩成一点：架构给出 c ≥ 1/2（无条件，恒成立），RH 要求 c ≤ 1/2，两者只在 m = √x 处相接。')
para('这与 42 号是同一个不等式。那里 (II.44) 说几何平均不超过最大奇异值，(1/r)Σlog σ_i ≤ log σ_max；这里说 max(x/m, m) ≥ √(x/m · m)。两处独立出现，两次都把 1/2 顶出来——1/2 不是这个构造的参数，是 AM–GM 的影子。')

heading('5　单侧性不是漏洞')
para('上一轮我判过：(M) 是单侧界，而偏离临界线的零点给出正负两侧的振荡，故一条单侧界排除不了它。这个判断是错的，源稿恰好在末段用尽了单侧性——而且 (M) 比“单侧”还弱一档：连绝对值都没有，是符号均值。')
para('印刷页 21–22 的机制是：取 ζ(s)^{3o+1} 与各 L(s, ψ_j) 之积，系数全正，零点处重数相加；对 L 函数不能先排除实零点 β，而在这样的零点附近变换的 residue 是 1/(β(1−β)) 的正倍数，若它是离实点最近的极点，各阶导数大小约 (σ−β)^{−j−1} 且「residue 的固定符号使它们取正值」。单侧的爆发撞上单侧的上界，β > θ 时与 Part II §1 的区间引理矛盾。')
para('负侧不需要控制，因为它不出现在爆发的符号里。这是设计，不是缺口。')

heading('6　判词')
para('设 (M) 的预算为 x^{c}，链给出的结论是「无 Re s > θ 的零点」，θ 与 κ 的关系由 35 号给出：')
formula('c = θ = κ/(1+κ)', size=12)
para('RH 当且仅当 κ = 1，即 c = 1/2。三条边界：')
para('c < 1/2：本构型给不出来（第 4 节的 AM–GM 下界是无条件的）。', indent=True)
para('c = 1/2：结论恰为 RH。源稿坐在这里，两端同时收紧。', indent=True)
para('c > 1/2：只有 β > c 的无零点条带。κ = 2 给 c = 2/3，即 35 号岔路③——它不是另一条路，是同一条路在 c = 2/3 处的退化。', indent=True)
para('所以 (M) 的“深度”不是修辞：它与 RH 同级、等强、且可行域只有一点。这也解释了为什么没有现成定理可以喂给它——一个与 RH 等强的东西，不会由弱于它的工具产生。')

heading('7　订正')
para('一，上一版说 (M) 的精度是相对的 (log x)^{O(1)}，错。Estimate A 是绝对 x^{1/2+C′ε} 界。')
para('二，上一版说单侧界“形式上不可能”排除偏离临界线的零点，错。见第 5 节，且 (M) 连绝对值都没有，单侧是设计。')
para('三，上一版把 40 号的“单点存在”用到 (M) 上，错；(M) 的量词是 ∀x ∃构造。')
para('四，回原 PDF 核对后，发现我们 txt 副本三处转写错误，均已改正：')
para('(a) (I.30) 丢了外层因子 x^{Cε} 与括号，把四项写成四个独立加项，并把 x·m/k 误作 x^m/k。我据此判过“该行读数异常、需核”，实为 x·m/k = x^{−3}，是全式最宽松的一项。这条错会让人误以为预算里有一项失控。', indent=True)
para('(b) 密度条件 |T|/n ≥ (1/2)x^{−ε/8} 被写成 12x^{−ε/8}（分数 1/2 被压成 12）。', indent=True)
para('(c) 例子里的 a = 10⁴ 被写成 104。', indent=True)
para('三处都不改变第 3–6 节的结论，但 (a) 改变了第 4 节的表——本版表 2 已按 PDF 重排。')

heading('8　证据与下一步')
para('已核对：印刷页 14（(M) 方框、B 的定义、m/k/n 与两条密度条件）、页 15（(I.28)(I.29)(I.30)、Estimate A/B/C）、页 21–22（单侧与 θ 的终段）。核对方法：PyMuPDF 按词取坐标复排显示式，再以 8 倍放大裁图目视确认上标与括号。截图存于 _pdf_I30.png、_pdf_p14.png。')
para('待核一项：36 号拟合的 κ̂ = 0.852 对应 c = 0.460，比临界值低 15%，是全系列唯一一处数字站在我们这一边的地方——但它来自拟合，不是证明，只能当旁证。')
para('下一步不应再碰 (III.69)。该做的是核对表 2 前两行那两个等号：x/m 与 m 是否真的在源稿的构造里成立，而不是只在参数表里被声明。这一对是 AM–GM 的两条腿，任何一条断掉，c 就掉出 1/2，整条链只余 β > c 的条带。')

doc.save(OUT)
print('saved', OUT)