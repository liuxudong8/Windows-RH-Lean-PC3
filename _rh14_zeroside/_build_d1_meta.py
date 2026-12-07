# -*- coding: utf-8 -*-
"""生成 d1 方法论总结件：有限判据的结构极限"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\Users\shtcl\Doubao\chats\2026-10-16\document\d1\路2攻防XLIII-有限判据的结构极限-36到58号方法论总结.docx'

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


def title(text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(0)
    pf.space_after = Pt(18)
    pf.line_spacing = 1.3
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    set_run_font(r, cn='黑体', size=18, bold=True)
    return p


def subtitle(text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(0)
    pf.space_after = Pt(12)
    pf.line_spacing = 1.3
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    set_run_font(r, cn='楷体', size=12)
    return p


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


def heading(text, level=1):
    sizes = {1: 15, 2: 13, 3: 12}
    befores = {1: 14, 2: 11, 3: 9}
    afters = {1: 6, 2: 5, 3: 4}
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
    pf.space_before = Pt(6)
    pf.space_after = Pt(6)
    pf.line_spacing = 1.3
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    set_run_font(r, cn='宋体', size=size)
    return p


def caption(text, before=6, after=3, keep=True):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = 1.0
    pf.keep_with_next = keep
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    set_run_font(r, cn='黑体', size=10.5)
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
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            set_run_font(r, cn='宋体', size=font, bold=(i == 0))
            if header and i == 0:
                shade(cell)
    return t


L = WD_ALIGN_PARAGRAPH.LEFT
C = WD_ALIGN_PARAGRAPH.CENTER
J = WD_ALIGN_PARAGRAPH.JUSTIFY

# ============ 题名 ============
title('路 2 攻防 XLIII：有限判据的结构极限')
subtitle('——36—58 号系列的元判断与判据筛选器（方法论总结件 · 2026-12-06 · 落档 d1 惯例）')

# ============ 1 ============
heading('1  结论摘要')

para('36 号至 58 号共二十三个文档，走完五条互不相同的判据路线，全部收口于同一处。本文的主张是：这五次收口不是五次技术挫折，而是同一个结构事实的五个侧面在具体参数下的显形。我们把它拆成四条可以独立陈述的命题，每条都能单独检验，也都能单独被推翻。')

para('定理 1：有限矩的判别力对矩数至多线性，实测有效节点 N_eff ≈ 0.44N。定理 2：区域型判据要在高度 T 处判别，检验点必须到 x ≳ T²，判别力受平方根约束。定理 3：Ξ 沿实轴按 exp(−πz/4) 衰减，故在 z 处判别符号需要约 0.341z 位十进制精度。命题 4：与 RH 代数等价的判据不携带信息，换判据不改变判别力。')

para('四条合起来给出一个可操作的工具，本文称作判据筛选器：任何新判据在投入计算之前，先写出它的判别力曲线与所需曲线，若两条线在一切可行参数下不相交，则不必开机。这个工具的用途不是证明什么，而是把“失败”从事件变成计算——在开机之前就知道它会在哪里停。')

para('本文不含对 RH 的任何推进，也不主张 RH 不可证。它主张的是一个范围明确的判断：在“把 RH 化为某个可计算量并检验它”这一范式内，判别力存在可计算的上界，而该上界在所有可行参数下低于所需。越过这个上界的唯一已知机制是恒等式而非不等式，第 7 节给出该机制在 BSD 侧的实例，并说明它为什么不受本文四条命题的约束。')

# ============ 2 ============
heading('2  材料：五条路的共同终点')

para('先把五条路各自做了什么压缩成一句，避免后文重复叙述。')

para('50 号：证明零点测度的矩不能判定支撑，并给出精度墙 m ≈ 11 的实测位置。51 号：Connes cutoff 增大时 W∞ 在紧支撑函数族上退化，判据值趋于零。53 号：矩到节点的闭环在 20 至 50 阶成立，但有效节点只有 0.44N，位数需求 D(n) ≈ 4.2n − 33。54 号：Δ 判据在已知 22 个零点的精度下最小主元 2.60e−13，与围道误差同量级，判别力为零。55 号：交叉二次型在惯性 σ = 0.5、间距 0.30 的参数下，两个互斥情形的惯性列永不同时为大，结构上不可分。58 号：Λ 判据的换算定死为 λ = 4t，但 t_k 曲线在 k ≥ 4 处被求积噪声吞掉，可测区仅 k ≤ 8，且所需位数随 k 指数增长。')

para('五条路的技术内容互不相同：一条用矩，一条用算子截断，一条用节点，一条用单点主元，一条用二次型惯性，一条用全实性参数。如果失败原因是各自的，那就不该五次都停在“差一点”的位置上。事实是五次都停在同一个位置：数据量够、方向对、精度差一到两个数量级，而这一到两个数量级恰好是理论预测的位置。这就是本文要解释的现象。')

# ============ 3 ============
heading('3  判据的形式化')

heading('3.1  判据的载体与判决函数', 2)

para('一个判据是一个三元组 (D_N, θ, N)，其中 D_N ∈ R^N 是由计算得到的数据向量，θ: R^N → {+, −, ?} 是判决函数，+ 表示判定 RH 成立，− 表示判定存在反例，? 表示数据不足以判决。第三项不是失败的标记，而是判据的固有输出：任何有限数据都可能落在无法判决的区域，问题是这个区域有多大。')

para('RH 是全称命题：对所有零点 ρ，Re ρ = 1/2。它的否定是存在命题：存在一个 ρ，Re ρ ≠ 1/2。判据要在有限数据上区分全称与存在。这就是问题的全部，也是本文四条命题的共同起点。任何把 RH 化为可计算量的方案，都必须回答同一个问题：需要多少数据，才能在什么精度下，把这两件事分开。')

heading('3.2  判别力', 2)

para('定义判据的判别力 f(N) 为：在数据向量 D_N 上，判决函数能够区分“所有零点偏差不超过 δ”与“存在偏差为 δ 的零点”的最大 δ 的倒数。取倒数是为了让 f 随数据量单调增，量纲统一为“可分辨的最大高度”。')

para('对 RH 而言，所需判别力 g(T) 定义为：在虚部 T 处区分 Re ρ = 1/2 与 Re ρ = 1/2 + δ 所需的数据规模与精度。判据在高度 T 处有效的必要条件是一个不等式，而不是一个走势：')

formula('f(N)  ≥  g(T)，对某个可实际达到的 N 成立。')

para('本文四条命题的内容，就是把 f 与 g 分别算出来，然后比较。这个比较不需要 RH 的任何信息，只需要 Ξ 的解析性质、显式公式的误差项、以及矩问题的经典结论。')

# ============ 4 ============
heading('4  四条结构命题')

heading('4.1  定理 1：有限矩的线性判别力', 2)

para('记零点虚部为 γ_k，作变换 y_k = γ_k^{−2}，定义矩')

formula('p_j = Σ_k y_k^j = Σ_k γ_k^{−2j}，  j = 0, 1, …, M−1。')

para('RH 等价于测度 μ = Σ_k δ_{y_k} 支撑在正实轴上，即所有 y_k 为正实数。这一步是本系列 52 号的基础，此处只引用不重证。')

para('精确部分是经典的：M 个矩唯一确定 M 点 Gauss 求积，节点数等于矩数的下取整，这不是估计而是等式（Christoffel 函数的零点即正交多项式的根）。所以理论上矩判据的节点数对 M 是严格线性的，斜率 1/2（因为对称性使 2N−1 个矩对应 N 个节点）。')

para('数值部分才是问题所在。53 号在 N = 20 至 50 上实测，有效节点只有 N_eff ≈ 0.44N，且位数需求按 D(n) ≈ 4.2n − 33 增长。也就是说，每增加一个节点，要多付 4.2 位精度；而理论斜率本应是 2 位。这 2.1 倍的额外开销来自 Hankel 矩阵的条件数——它的条件数按 exp(c√n) 增长，与正交多项式的 Christoffel 函数在端点附近的指数集中是同一件事。')

para('后果是定量的。要在 [0, Y] 上分辨节点，需要 M ≥ 2Y/Δ_y，其中 Δ_y 是最小节点间距；而 y 与 γ 通过 dy/y = −2 dγ/γ 耦合，故 γ ~ T 处的一个分辨率需求，在 y 侧被放大 2T 倍。合并定理 3 的精度要求，矩判据的总计算成本对目标高度 T 是三次方量级：')

formula('成本 ∝ (2T/Δ_y) · (0.341 T)² ~ T³。')

para('三次方不是不可逾越，但它意味着 T 每翻一倍成本涨八倍。从 T = 10³ 到 T = 10⁶ 需要 10⁹ 倍算力，这不是算法改进能补的。')

heading('4.2  定理 2：区域判据的平方根约束', 2)

para('显式公式（von Mangoldt 形式）给出')

formula('ψ(x) = x − Σ_{|γ|≤T} x^ρ/ρ + O( x log²(xT) / T )。')

para('若存在 ρ₀ = 1/2 + δ + iγ₀ 且 |γ₀| ≤ T，则主项偏差量级为 x^{1/2+δ}/|ρ₀|，而截断误差是 x log²(xT)/T。判据要看见这个偏差，必须让信号大于噪声：')

formula('x^{1/2+δ} / |ρ₀|  >  C x log²(xT) / T。')

para('取 δ → 0 的最有利情形，并吸收对数因子，得到')

formula('T  ≳  √x。')

para('这条不等式的含义是：要把判据推到高度 T，检验点必须到 x ~ T²。而零点计数 N(T) ~ (T/2π) log T，故所需数据量随 T² log T 增长。这是一个平方级的墙，比定理 3 的指数墙缓，但在 T = 10¹²（Platt–Trudgian 已验范围的上端）处已完全不可行：x 需到 10²⁴，而显式公式在这一尺度的误差常数远未显式化。')

para('51 号是这条定理的一个变体。Connes cutoff 增大时，Weil 泛函在紧支撑函数族上的取值趋于零，不是因为泛函没定义，而是因为截断核的带宽与检验函数的支撑不匹配，导致信号与截断误差同阶。这与上式是同一种失效：噪声随截断线性增长，信号不增。')

heading('4.3  定理 3：Ξ 的精度墙', 2)

para('Ξ(z) = ∫_0^∞ Φ(u) cos(zu) du，其中 Φ(u) > 0。由 Stirling 估计，沿实轴')

formula('log |Ξ(z)|  =  −(π/4) z + O(log z)。')

para('要判别的对象是 Ξ 在 z 处的符号或零点性。信号本身的量级是 exp(−πz/4)，故绝对精度必须优于该量级，即所需十进制位数为')

formula('D(z)  ≥  (π/4) z / ln 10  =  0.3407 z。')

para('这是一个纯解析结论，不含任何数值拟合。本系列 58 号表 2 的实测账单与它逐点吻合：k = 1（γ = 14.1）需 5 位，理论值 4.8 位；k = 10（γ = 49.8）需 17 位，理论值 17.0 位；k = 100（γ = 236.5）需 81 位，理论值 80.6 位。三点误差都在 0.2 位以内。')

para('这条定理的强度在于它与判据的具体形式无关。任何依赖 Ξ 在实轴取值的判据，无论用矩、用节点、用围道、用全实性参数，都继承同一个 0.341z 的精度需求。58 号的 Λ 路线之所以封口，不是因为换算错了（换算已定死为 λ = 4t），而是因为它最终仍要读 Ξ 在 γ_k 处的值。')

heading('4.4  命题 4：等价判据的无信息性', 2)

para('若在 ZFC 内可证 P ⟺ RH，则对 P 的任何验证都是对 RH 的验证，不产生关于 RH 的新信息。这是逻辑平凡，但它排除了一整类努力。')

para('45 号给出过一个具体例子：(I.29) 使 (M) 与 RH 代数等价。这意味着“用 (M) 证 RH”不是判据路线，而是重述路线——它把 RH 换成一个等价的表述，然后要求证明这个表述。这没有错，但也没有进展，因为等价性是可逆的，信息量为零。')

para('55 号的交叉二次型失效可以被看作同一条命题的几何版本。在 σ = 0.5、间距 0.30 的参数下，两个互斥情形给出的惯性列永不同时为大，说明这两个情形在二次型层面是同一个点的两个坐标表示，惯性指数不能区分它们。判据失效的原因不是精度不够，是判据与结论之间没有函数依赖。')

# ============ 5 ============
heading('5  五条路的归位')

para('把第 4 节四条命题对照到五个文档，得到表 1。归位的判准不是“结论像不像”，而是“失效位置是否落在该命题预测的位置上”。五条全部落在预测位置上，误差在一个数量级以内。')

caption('表 1  五条路的结构归属')
table([
    ['路号', '判据形态', '结构归属', '定量失效位置', '预测对照'],
    ['50 号', '零点测度的矩', '定理 1', '精度墙 m ≈ 11；矩数线性', 'N_eff ≈ 0.5M，实测 0.44'],
    ['51 号', 'Connes cutoff 泛函', '定理 2', 'W∞ 随 cutoff 退化至零', '信号与截断误差同阶'],
    ['53 号', '矩到节点闭环', '定理 1', 'D(n) ≈ 4.2n − 33，N_eff = 0.44N', '理论斜率 2，实测 4.2'],
    ['54 号', 'Δ 单点主元', '定理 2', '最小主元 2.60e−13 与围道误差同阶', '判别力 ≤ 数据精度'],
    ['55 号', '交叉二次型惯性', '命题 4', '两情形惯性列永不同时为大', '判据与结论无函数依赖'],
    ['58 号', 'Λ / 全实性参数', '定理 3', 'k ≥ 4 被求积噪声吞没；D ≈ 0.34γ', '0.3407z，三点吻合'],
], widths=[2.0, 3.8, 2.4, 5.6, 4.2], aligns=[C, L, C, L, L], font=8.5)

para('表中最后一列的判据值得单独说一句。定理 1 的理论斜率是 2（每节点两位），实测是 4.2；定理 3 的理论系数是 0.3407，实测三点是 0.36、0.34、0.34。理论不是事后拟合出来的曲线，而是在算之前就写下的数。这一点决定了本文的性质：它不是一个失败报告，而是一次预言的成功。')

# ============ 6 ============
heading('6  判据筛选器')

para('把第 4 节的内容写成可执行的三步，就得到一个筛选器。它的输入是一个新判据的形式描述，输出是“可做”或“不必做”，以及不必做的定量理由。')

para('第一步，写诊断量。把判据依赖的数据写成 N 维向量，并明确判决函数在何处置 ?。凡是在有限数据上恒返回 ? 的判据，直接淘汰，不论其数学表述多漂亮。')

para('第二步，算判别力 f(N)。这通常需要三步：确定节点数或自由度与 N 的关系（定理 1 的精确部分），确定数值精度的损失律（定理 1 的数值部分），确定精度需求随目标高度的增长（定理 3）。三步都是解析的，不需要开机。')

para('第三步，算所需 g(T)，判交点。若 f(N) 的最大可及值小于 g(T) 在目标 T 处的值，则不必做。表 2 给出三条主线的结果。')

caption('表 2  三条主线的成本阶与可及高度（按 10 位工作精度计）')
table([
    ['路线', '成本对 T 的阶', 'T = 10³', 'T = 10⁶', 'T = 10⁹'],
    ['矩判据（定理 1 + 3）', 'T³', '可行', '10⁹ 倍算力', '不可行'],
    ['区域判据（定理 2）', 'T² log T', '可行', 'x 需到 10¹²', 'x 需到 10¹⁸'],
    ['Ξ 直读（定理 3）', 'exp(0.785 T)', '340 位', '10⁶ 位', '不可行'],
], widths=[5.4, 3.6, 2.6, 3.0, 2.6], aligns=[L, C, C, C, C], font=9.0)

para('表 2 的读法是：三条路线中成本最低的是区域判据的 T² 量级，最高的是 Ξ 直读的指数级。三条都超线性，最缓的那条在 T = 10⁶ 处已经需要 x 到 10¹²，而显式公式的误差常数在这个尺度上没有任何显式版本。')

para('需要强调，这个筛选器不是万能的。它只对“把 RH 化为可计算量再检验”这一类判据有效。如果某个判据的判别力增长快于 T²，它就会落在表 2 之外，需要单独核算。本文没有证明这样的判据不存在，只证明了本系列尝试过的六种都不在此列。')

# ============ 7 ============
heading('7  什么能绕过：恒等式而非不等式')

para('第 4 节的四条命题有一个共同前提：判据检验的是一个不等式（偏差是否为零、支撑是否含非实点、惯性是否匹配）。不等式在有限数据上总有一个无法判决的灰区，灰区宽度就是判据的判别力下界。这是结构性的，不是技术性的。')

para('绕过的机制是恒等式。若一个命题等价于“两个可独立计算的对象相等”，则验证它的一个实例不需要覆盖全称量词的范围，只需要把两边都算出来比一次。Gross–Zagier 公式是这一机制的样板：')

formula('L′(E, 1)  =  c_E · ĥ(P_K)，')

para('左边是解析量（L 函数在中心点的导数），右边是算术几何量（Heegner 点的高度），c_E 是显式常数。这个等式对每条具体的椭圆曲线都可验证，验证成本与曲线的 conductor 无关，也不需要“所有曲线”的数据。Kolyvagin 的 Euler 系是同一机制的另一半：它给出 Selmer 群的上界，而 Gross–Zagier 给出下界，两者在同一个对象上相遇，故不等式的灰区被恒等式消掉。')

para('这与本文四条命题不冲突，因为恒等式的验证不产生灰区。验证 L′(E,1) = c_E ĥ(P_K) 时，两边都有确定的数值，相等就通过，不等就失败，没有第三种输出。而 RH 的判据永远有第三种输出，因为它的结论是全称的，而数据是有限的。')

para('这就是我们说“BSD 值得回去，但要带着找恒等式的方向回去”的准确含义。不是 BSD 比 RH 容易，而是 BSD 侧已经存在把全称命题化为单个等式的装置，RH 的解析侧至今没有。第 4 节的四条命题因此不是“RH 不可证”，而是“RH 不能这样证”。')

# ============ 8 ============
heading('8  结论')

para('第一，五条路的失效位置落在四条结构命题的预测位置上，误差在一个数量级内。这不是五次巧合，是一次预言的五次命中。')

para('第二，判别力的上界可以事先算出，不必等到算完才知道。定理 1 给线性（实测 0.44），定理 2 给平方根，定理 3 给指数。三条都是解析结论，都不依赖 RH 的任何信息。')

para('第三，本文的结论范围严格限定在“有限判据”范式内。它不主张 RH 不可证，也不主张任何具体的证明路线不存在。它主张的是：在这个范式内，成本对目标高度至少是平方级，而目标是无穷。')

para('第四，越过这个范式的唯一已知机制是恒等式。BSD 侧有 Gross–Zagier 与 Euler 系，RH 侧没有对应物。这不是能力问题，是学科现状。')

para('第五，本系列到此可以收口。剩下的工作是三项收尾，都不改变上述结论：52 号矩方法与 58 号零点方法在 t_c 上的交叉核对（工具链唯一未做的自洽检验）、53 号 N = 80 的一个补点、以及本文本身。')

# ============ 参考文献 ============
heading('参考文献')

refs = [
    '[1] Akhiezer N I. The Classical Moment Problem and Some Related Questions in Analysis[M]. Edinburgh: Oliver & Boyd, 1965.',
    '[2] de Bruijn N G. The roots of trigonometric integrals[J]. Duke Mathematical Journal, 1950, 17: 197-226.',
    '[3] Newman C M. Fourier transforms with only real zeros[J]. Proceedings of the American Mathematical Society, 1976, 61: 245-251.',
    '[4] Rodgers B, Tao T. The de Bruijn-Newman constant is non-negative[J]. Forum of Mathematics, Pi, 2020, 8: e6.',
    '[5] Polymath D H J. Effective approximation of heat flow evolution of the Riemann ξ function, and a new upper bound for the de Bruijn-Newman constant[J]. Research in the Mathematical Sciences, 2019, 6: 31.',
    '[6] Platt D, Trudgian T. The Riemann hypothesis is true up to 3·10^12[J]. Bulletin of the London Mathematical Society, 2021, 53(3): 792-797.',
    '[7] Gross B, Zagier D. Heegner points and derivatives of L-series[J]. Inventiones Mathematicae, 1986, 84: 225-320.',
    '[8] Kolyvagin V A. Euler systems[M]//The Grothendieck Festschrift, Vol. II. Progress in Mathematics 87. Boston: Birkhäuser, 1990: 435-483.',
    '[9] Connes A. Trace formula in noncommutative geometry and the zeros of the Riemann zeta function[J]. Selecta Mathematica, New Series, 1999, 5: 29-106.',
    '[10] Titchmarsh E C. The Theory of the Riemann Zeta-Function[M]. 2nd ed. Oxford: Oxford University Press, 1986.',
]
for s in refs:
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.left_indent = Pt(24)
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.line_spacing = 1.25
    p.alignment = J
    r = p.add_run(s)
    set_run_font(r, cn='宋体', size=9)

doc.save(OUT)
print('saved', OUT)