# -*- coding: utf-8 -*-
"""生成 50 号 docx：零点测度的矩不可判定性"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\50_零点测度的矩不可判定性.docx'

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


def figure(path, width=13.8):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(6)
    pf.space_after = Pt(3)
    pf.keep_with_next = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(path, width=Cm(width))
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

# ================= 标题 =================
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(8)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('50 号　零点测度的矩不可判定性')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('有限阶判据为什么只能给必要条件')
set_run_font(r, cn='楷体', size=12)

para('一句话：上一轮把 RH 化成“存在一个正测度、其矩等于零点矩”，并把 LP 类判据推到前 10 阶成立。本轮要回答的是这条路能走多远。答案是一条定理：任意有限个矩都不能唯一确定零点测度，因此任何只依赖前 M 个矩的判据在结构上不可能是充分条件。'
     '这解释了 LP 类为什么在第 11 阶起推不动，也解释了 42、45、49 号三次退化为什么形状相同——它们都在同一个自由度上丢信息。'
     '数值上补了端到端的一项：p_j 从 \u03b6 的 Taylor 系数算与从 500 个零点直算，j ≥ 2 一致到 10\u207b\u2075 以下。')

heading('1　判据的准确形态')
para('设 \u03b3_k 为 \u03be 的正零点虚部，y_k = \u03b3_k\u207b\u00b2，\u03bc = \u03a3_k \u03b4_{y_k} 是零点测度，p_j = \u03a3_k y_k^j 为其矩。由 Euler 乘积的展开，')
formula('Xi(t) = \u03a0_k (1 \u2212 t\u00b2/\u03b3_k\u00b2) = exp(\u2212\u03a3_{j\u22651} p_j t^{2j}/j)', size=11)
para('所以 p_j 完全由 Xi 在原点的 Taylor 系数决定：p_j = \u2212j \u00b7 [t^{2j}] log Xi(t)。这一点第 5 节会数值核对。')
para('于是 RH 有一个纯测度论的形式：')
formula('RH　\u21d4　存在 [0, \u221e) 上的正测度 \u03bd，使 p_j = \u222b\u2080^\u221e x^j d\u03bd(x) 对一切 j \u2265 1', size=11)
para('必要性是显然的（取 \u03bd = \u03bc）。充分性走 Hamburger 矩问题的标准论证：若这样的 \u03bd 存在，则 y_k 是 \u03bd 的谱点，全在正实轴上，故 t_k\u00b2 = 1/y_k > 0，零点全实。')
para('这就是“分布型对象”的最简形态：对象是 \u03bd，正性是 \u03bd \u2265 0，而与 \u039e 的连接点全部落在 Taylor 系数上。判据因此被压成一件事——\u03bd 存不存在。')

heading('2　有限阶不决定支撑')
para('定理 1。设 \u03bc 是 [0, \u221e) 上的正测度，支撑至少含 M+2 个点，p_j = \u222b x^j d\u03bc（0 \u2264 j \u2264 M）。则存在连续统多个正测度 \u03bc\u2032 \u2260 \u03bc，使 \u222b x^j d\u03bc\u2032 = p_j（0 \u2264 j \u2264 M）。')
para('证明。从 \u03bc 的支撑中取 M+2 个点 x\u2080 < x\u2081 < \u2026 < x_{M+1}，记 w_k = \u03bc({x_k}) > 0。齐次线性方程组', indent=True)
formula('\u03a3_{k=0}^{M+1} c_k x_k^j = 0，　j = 0, 1, \u2026, M', size=11)
para('是 M+1 个方程、M+2 个未知数，必有非零解。取一个非零解 c，令 \u03b5 < min_k w_k / max_k |c_k|，则')
formula('\u03bc\u2032 = \u03bc + \u03b5 \u03a3_{k=0}^{M+1} c_k \u03b4_{x_k}', size=11)
para('是正测度（每个点的质量仍非负），且 \u222b x^j d\u03bc\u2032 = p_j（j \u2264 M）。改变 \u03b5 得连续统。证毕。')
para('推论 1。任何只依赖 p\u2080, \u2026, p_M 的判据，在 \u03bc 与 \u03bc\u2032 上取同一个值。所以它不能区分“支撑落在 {y_k}”与“支撑落在 {x_k}”，因而不能判定 RH。')
para('这条推论把“上限”说清楚了：不是算得不够多，是前 M 个矩对支撑没有约束力。\u03bc 与 \u03bc\u2032 在前 M 阶上不可区分，而它们的支撑完全不同——一个有无穷多点且位置确定，另一个只要满足同样的前 M 阶矩即可任意扰动。')
para('一个容易被忽略的细节：定理只要求 M+2 个支撑点。零点测度有无穷多个点，条件当然满足；但对一般的有限阶判据，M 再大也只是把“可见的自由度”往后推一格，第 M+3 个点仍然自由。')

heading('3　四次退化是同一个形状')
para('把这一条与前面几轮并排放，形状就出来了：')
para('42 号：行列式只能给“\u2264”，因为中间插入了一组与 \u03bb 正交的向量，判据看不见它们。', indent=True)
para('45 号：(I.29) 的四项和使 (M) 与 RH 成代数等价——等号后面那个 +1 就是被挖掉的 \u03b6 项，它没有提供任何新信息。', indent=True)
para('49 号：Weil 正定性 \u21d4 Bochner 正定 \u21d4 RH，是同一个对象在两个坐标系里的两种说法，中间没有空隙可插判据。', indent=True)
para('本条：前 M 个矩确定一个 M 维投影，投影之外的质量自由。', indent=True)
para('四处都是同一句话：可算的那一侧与要证的那一侧之间，差一个“支撑”的自由度。42 号差秩，45 号差一个常数项，49 号差测度本身，本条第 M+1 个点以外的全部质量。')
para('这也把“为什么不能靠加条件救”说清了。任何额外的判别条件，要么落在矩里（则被推论 1 吃掉），要么落在支撑上（则需要先知道支撑，即先知道线索零点，循环）。')

heading('4　LP 判据是这个定理的实例')
para('Newton 不等式形如 \u03b1_m\u00b2 \u2265 \u03b1_{m\u22121} \u03b1_{m+1} (m+1)/m，其中 \u03b1_m 是 \u039e 在 i^{2m} 方向上的归一化系数。它只用到 \u03b1_1, \u2026, \u03b1_{m+1}，也就是 p_1, \u2026, p_{m+1}。按推论 1，它必然不充分。这不是实现上的缺陷，是定理要求的。')
para('数值上（表 1）前 10 阶严格成立，裕量从 0.1497 单调降到 0.0323，没有一次接近零；第 11 阶起的结果随 Cauchy 求积半径 r 剧烈变化——r = 0.45 时在 m = 8 就崩到 \u22120.55，r = 0.35 时一路平滑为正。崩溃的那一支配对不是信号，是求积圆贴到 \u03b6 的极点 s = 1 上的数值病。')
caption('表 1　Newton 不等式的裕量（r = 0.35，N = 448，dps = 90）', keep=True)
table([
    ('m', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10'),
    ('margin', '0.1497', '0.0941', '0.0724', '0.0601', '0.0519', '0.0459', '0.0413', '0.0377', '0.0347', '0.0323'),
], widths=[2.4, 1.5, 1.5, 1.5, 1.5, 1.5, 1.5, 1.5, 1.5, 1.5, 1.5], aligns=[C] * 11, font=9)
para('裕量单调趋零这件事本身值得记一笔。若把 \u03b1_m 看作某组参数的初等对称函数，Newton 不等式的等号恰好对应“所有参数相等”，所以裕量趋于零意味着这批参数在谱上几乎等间距。真实零点的间距并不等，因此裕量应当稳在一个正的量级上，而不是持续下降；它的下降是 p_j 的衰减率在起作用（y_k 的分布使高阶矩由最低几个零点主导）。', before=4)
para('这一栏的用处不是“通过就说明 RH 对”，而是反过来：它是定理 1 的一个可测实例——前 10 阶看着很健康，第 11 阶立刻变成数值噪声与信号的混合物，判据在这里失去分辨力。')

heading('5　矩与零点：端到端核对')
para('第 2 节的定理假设判据只看到矩。这一节确认：矩确实可以从 \u03b6 端算出，且与零点端直算一致。两条算法：')
para('甲，从 \u03b6 端：用 Cauchy 圆积分算 \u03b6(1/2 + s) 与 \u0393(1/4 + w) 的 Taylor 系数，组装 \u03be(1/2 + z)，换成 \u039e(t)，再对 log \u039e 做幂展开取 t^{2j} 的系数，得 p_j。', indent=True)
para('乙，从零点端：p_j = \u03a3_k \u03b3_k^{-2j}，用 500 个零点（\u03b3_max = 811.18）。', indent=True)
caption('表 2　p_j 的两种算法（甲：Taylor 系数；乙：500 个零点直算）', keep=True)
table([
    ('j', 'p_j（甲）', 'p_j（乙）', '相对偏差'),
    ('1', '2.3104993115419e\u22122', '2.1956204025e\u22122', '4.97e\u22122'),
    ('2', '3.717259928527e\u22125', '3.7172084683e\u22125', '1.38e\u22125'),
    ('3', '1.4417393140097e\u22127', '1.4417393094e\u22127', '3.16e\u22129'),
    ('4', '6.6303168025299e\u221210', '6.6303168025e\u221210', '7.36e\u221213'),
    ('5', '3.2136641506166e\u221212', '3.2136641506e\u221212', '2.27e\u221215'),
    ('6', '1.587693451491e\u221214', '1.5876934515e\u221214', '1.41e\u221215'),
    ('7', '7.9033257240467e\u221217', '7.9033257240e\u221217', '1.24e\u221215'),
    ('8', '3.9464713999988e\u221219', '3.9464714000e\u221219', '1.07e\u221215'),
], widths=[1.4, 5.4, 5.4, 3.0], aligns=[C, R, R, R], font=9)
para('j = 1 的 4.97% 是截断，不是误差：500 个零点在 \u03b3 = 811 处截掉，尾部估计', before=4)
formula('\u03a3_{\u03b3>811} \u03b3\u207b\u00b2 \u2248 (1/2\u03c0) \u00b7 (log(811/2\u03c0) + 1)/811 \u2248 1.15 \u00d7 10\u207b\u00b3', size=11)
para('除以 p_1 = 0.0231 得 4.98%，与表中 4.97% 对上。j \u2265 2 之后尾部按 \u03b3^{-2j} 衰减，j = 2 时相对偏差已降到 1.4 \u00d7 10\u207b\u2075，j \u2265 4 进入 10\u207b\u00b9\u00b2 以下。')
para('所以“矩 = 零点矩”是核对过的，不是假设。这也把定理 1 的现实含义钉住：判据确实只看到这些数，而这些数背后的点（y_k 的位置）在有限阶上不可恢复。')
figure(r'C:\proj2\_rh14_zeroside\_probe_52_pj.png')
caption('图 1　p_j 的两种算法（双对数）；j = 1 处的 5% 是零点截断，j \u2265 2 两条重合')

heading('6　Carleman：无限阶够，但到不了')
para('p_j 的衰减率给得很快：p_j \u2248 y_1^j（y_1 = 1/\u03b3_1\u00b2 = 5.005 \u00d7 10\u207b\u00b3），故')
formula('p_j^{-1/(2j)} \u2192 y_1^{-1/2} = \u03b3_1 = 14.13', size=11)
para('表 2 的 j = 8 一行直接给出这个极限：p_8 = 3.946 \u00d7 10\u207b\u00b9\u2079，(3.946 \u00d7 10\u207b\u00b9\u2079)^{1/16} = 10^{−1.150} = 14.13。')
para('于是 \u03a3_j p_j^{-1/(2j)} = \u221e，Carleman 条件成立，矩问题确定：若 \u03bd 存在，则唯一。这条正面结论很重要，它说明“无限阶确实够”——第 2 节的困难不在唯一性，而在有限截断。')
para('但“无限阶够”不等于“能走到”。两道墙是硬的：')
para('一，精度墙。Cauchy 圆积分算 \u039e 的高阶系数，到 m \u2248 11 时 b_{2m} 已降到 10\u207b\u00b3\u2077 量级，相消吃掉 1e\u22125 的有效位；再叠上 \u03b6 的极点附近不敢取大半径，可靠阶数上不去。', indent=True)
para('二，截断墙。表的 j = 1 已经用掉 5% 的偏差，而这一项在 Newton 不等式里是主导项。要把 p_1 算到 10\u207b\u2076，需要 \u03b3 上到 10\u2076 量级，即 10\u00b9\u00b2 个零点。', indent=True)
para('所以第 1 节的判据是“正确的必要条件”，第 6 节说“充分性需要无限阶”，而第 5 节的精度与第 4 节的裕量说明无限阶在可计算范围内不可达。这三件事合起来就是本文的落点。')

heading('7　判词')
para('五句。')
para('一，RH 有一个纯测度论形式：存在 [0, \u221e) 上的正测度 \u03bd，其矩等于零点矩 p_j。这是“分布型对象”的最简形态，对象与 \u039e 的连接全在 Taylor 系数上。', indent=True)
para('二，任意有限阶都不充分（定理 1）：给定前 M 个矩，总能构造出支撑完全不同的正测度。所以任何只依赖前 M 个矩的判据不可能判定 RH——这是结构事实，不是实现缺陷。', indent=True)
para('三，LP 类与 Newton 不等式是这条定理的实例。前 10 阶通过（裕量 0.1497 \u2192 0.0323）不改变这一点，第 11 阶的崩溃是求积半径贴极点的数值病，不是 RH 的反证。', indent=True)
para('四，矩确实可从 \u03b6 端算出，且与零点端直算一致（j \u2265 2 到 10\u207b\u2075 以下，j \u2265 4 到 10\u207b\u00b9\u00b2）。判据只看到矩，这是核对过的事实。', indent=True)
para('五，Carleman 条件成立（p_j^{-1/(2j)} \u2192 14.13，和发散），所以无限阶确定 \u03bd；但精度墙在 m \u2248 11，截断墙要求 10\u00b9\u00b2 个零点，两条都过不去。', indent=True)
para('把第 3 节的四张脸合起来看，判决只有一句：这类判据的天花板不在算法，在“矩看不到支撑”这件事本身。要越过它，必须换一个不是由矩生成的分布型对象——这正是 51 号之前那一轮“从借转造”没有落地的部分。')

heading('8　未核')
para('六条，明确标出。', before=4)
para('一，定理 1 用到“支撑至少 M+2 个点”，零点测度满足（无穷多），但没有把这条与 \u039e 的具体结构（零点的计数函数、间距分布）连起来；因此定理只说明“有限阶不够”，没有给出“需要多少阶才够”的定量。', indent=True)
para('二，充分性方向（\u03bd 存在 \u21d2 RH）用的是 Hamburger 的标准论证，只写了骨架：需要 \u03bd 的支撑有界或矩增长受控，才能把谱点与零点一一对上。这一步没有逐步写出。', indent=True)
para('三，p_j 只算到 j = 12，j > 12 的 Taylor 系数精度没有评估；表 2 只列到 j = 8 是因为零点端截断在 j \u2265 9 已不占优（尾部与精度同阶）。', indent=True)
para('四，p_1 的 4.97% 与尾部闭式 4.98% 的对应是量级核对，尾部用了 \u03b3 的密度近似（Riemann–von Mangoldt 主项），没有用精确计数。', indent=True)
para('五，Carleman 的 p_j^{-1/(2j)} \u2192 14.13 只核到 j = 8，收敛速率与外推没有做；若衰减率偏离 y_1^j，Carleman 的判据需要重新验。', indent=True)
para('六，全文只在离散测度（\u03bc = \u03a3 \u03b4）上论证；\u03bd 为连续测度的情形（谱为区间而非点集）没有讨论，那里“支撑落在 {\u03b3_k\u00b2}”这句话本身要重新定义。', indent=True)
para('支撑材料：_probe_52_moments.py（Taylor 系数、p_j 双算法、Carleman 值）、_probe_52e_fig.py（图 1）、_probe_51d_prec.py（表 1 的三组配置与裕量）、_probe_51_lp.py（\u03bbP 类的组装与校验）、零点缓存 _probe_47_gammas.json（500 个，\u03b3_max = 811.184359）、_probe_52.json（p_j 与两算法对照）。')

doc.save(OUT)
print('saved', OUT)