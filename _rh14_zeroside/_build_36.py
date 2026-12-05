# -*- coding: utf-8 -*-
"""生成 36 号 docx：大小侧链界对 j 的依赖分离"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\36_大小侧链界对j的依赖分离.docx'

doc = Document()

# ---------- 页面 ----------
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
         before=0, after=0, spacing=1.5, style=None):
    p = doc.add_paragraph(style=style) if style else doc.add_paragraph()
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


def formula(text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(4)
    pf.space_after = Pt(4)
    pf.line_spacing = 1.5
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    set_run_font(r, cn='宋体', size=12)
    return p


def caption(text, before=4, after=4):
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


def tablenote(text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(2)
    pf.space_after = Pt(6)
    pf.line_spacing = 1.0
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(text)
    set_run_font(r, cn='宋体', size=9)
    return p


def shade(cell, color='D9D9D9'):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), color)
    tcPr.append(shd)


def table(rows, widths=None, header=True):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, row in enumerate(rows):
        tr = t.rows[i]
        trPr = tr._tr.get_or_add_trPr()
        cant = OxmlElement('w:cantSplit')
        trPr.append(cant)
        if header and i == 0:
            hdr = OxmlElement('w:tblHeader')
            trPr.append(hdr)
        for j, val in enumerate(row):
            cell = tr.cells[j]
            cell.vertical_alignment = 1  # center
            if widths:
                cell.width = Cm(widths[j])
            p = cell.paragraphs[0]
            pf = p.paragraph_format
            pf.first_line_indent = Pt(0)
            pf.space_before = Pt(2)
            pf.space_after = Pt(2)
            pf.line_spacing = 1.0
            if i == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER if j == 0 else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            set_run_font(r, cn='宋体', size=10.5, bold=(i == 0))
            if header and i == 0:
                shade(cell)
    return t


# ================= 正文 =================
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(18)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('36 号　大小侧链界对 j 的依赖分离')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(12)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('κ=1 是符号，不是相消')
set_run_font(r, cn='楷体', size=12)

para('一句话：Alpöge 主链的链界 (III.143)–(III.146) 对层号 j 的依赖只有线性项，且方向朝下，斜率由 (t+1) 与 t 的差恒为 1 决定；因此累计代价对链长 m 至多线性，κ≤1 在源稿口径下不需要新的构造。κ=1 的守卫是两条 [quoted] 输入 (a) 与 (d)，二者把 w 夹成一个窗口，窗口即 m 的上界。')
para('本文同时订正 35 号 §7.2 的一句口径错置，以及上一轮口头判断里的一处不准确。')

heading('1　为什么现在要做这件事')
para('35 号 §7.5 把任务 M1 写成四条验收，其中第 2 条是“κ=1：累计代价对 m 线性”。此前我们把第 2 条理解成“需要造一条每步边际代价 O(1) 的链”，并据此去对象层找“阿基米德参数随 j 一次增长（α=1）”的候选（_probe_M1_etatower.py），结论是否决。')
para('这一轮回到源稿核对，发现那条路问错了对象：源稿的 κ=1 既不靠参数随步增长，也不靠逐项相消，而是靠两个线性斜率之差恒为 1。本文把这个分离做出来并存档，目的是锁住 κ≤1 这个结论，防止它被后续轮次重新当成待证项。')

heading('2　源与定位')
para('文本依据为 C:\\proj2\\_alpoge\\alpoge_rh_cn.txt（下称源稿），对应关系如下。')
caption('表 1　本文用到的源稿位置')
table([
    ('内容', '位置'),
    ('ς、W、δ 的定义', '§III.4 “Row by row”，(III.65)（3949–3953 行）'),
    ('核度数与行长的公式', '(III.67)（3960 行）'),
    ('端点界 (d)：x₁=a_t、w+a_t≤a·rd_E', '“Row by row” 输入 (d)（3971–3972 行）'),
    ('W≥0、度数非负', '输入 (a)(c)（3957、3966 行）'),
    ('逐行比较的界', '(III.69)（3998 行）'),
    ('h_B,j 的定义', '(III.143)（6164 行）'),
    ('总装配', '(III.145)（6168 行）'),
    ('链界 Σ_j(v)', '(III.146)–(III.148)（6179–6182 行）'),
    ('装配到 (III.75)', '§III.7 开头与 (III.75)（5995–6014、4185 行）'),
], widths=[5.0, 10.5])
para('')
para('先记两条读源的结论，后面要用：其一，阶 a_t 只依赖列标签 t（它们属于集合 T⊂P），不依赖层号 j，j 只数“复合到第几层”；其二，图参数 ς 与 δ 是线性依赖 j 的，这一点上一轮口头判断里说得不准确，见第 6 节。')

heading('3　j 依赖的唯一来源')
para('由 (III.65)：')
formula('ς(j) = [k + (2j−1)(t+1)] / 2，　W(j) = w − ς(j)，　δ(j) = (j−1)t')
para('由 (III.67)：ν_i = W + x_i（1≤i≤k），R_i = W + y_i + δ（1≤i<k）。于是各量对 j 的斜率是：')
caption('表 2　斜率表（j→j+1）')
table([
    ('量', '斜率', '来源'),
    ('ς(j)', '+(t+1)', '(III.65)'),
    ('δ(j)', '+t', '(III.65)'),
    ('W(j)', '−(t+1)', 'W = w − ς'),
    ('ν₁(j) = W + a_t', '−(t+1)', '(III.67) + 输入 (d) 的 x₁=a_t'),
    ('R₁(j) = W + y₁ + δ', '−1', '−(t+1) + t = −1'),
], widths=[5.5, 3.5, 6.5])
para('')
para('最后一行是全部要害：−(t+1) + t = −1。两个线性增长之差恒为 1，所以钩长每步必减 1，核度数每步必减 t+1。这不是估计，是 (III.65) 的直接后果，与 k、t、w、a_t 取什么值无关。')
para('于是逐行比较的界 (III.69)')
formula('Σ_i h(ν_i) − log H(A_ρ⁺) ≤ h(ν₁) + B·L_a')
para('右端每一项都随 j 单调下降。每步代价记为 C(j) = h(ν₁(j)) + B·L_a，则 C(j) 单调下降。')

heading('4　累计代价：κ≤1，且有余量')
para('把第 3 节的斜率代入 S(m) = Σ_{j≤m} C(j)，取一组满足 (a)(d) 的实数做实测：k=20、t=3、w=1000、a_t=800、a·rd_E=2000、B=150、L_a=log(a·rd_E)、m≤200。')
caption('表 3　实测（_probe_M1_jsep.py / .json）')
table([
    ('量', '数值'),
    ('斜率 (ς, δ, W, ν₁, R₁)', '(+4, +3, −4, −4, −1)'),
    ('C(1)', '12 742.2'),
    ('C(200)', '6 992.7'),
    ('C 单调下降', '是'),
    ('S(m)/m（m=1→200）', '12 742 → 9 829'),
    ('S(m)/m²（m=1→200）', '12 742 → 49.1，继续下降'),
    ('log–log 拟合 κ̂（窗口 m∈[50,200]）', '0.852，R²=0.9988'),
    ('反事实（ν₁ 随 j 上升）κ̂', '1.214'),
], widths=[7.5, 8.0])
tablenote('注：本表参数（k=20、t=3、w=1000、a_t=800）在 j≤83 处违反盒数界 (III.70)，其临界值为 ς*=341.25，即 j≥84 才满足。故本表只作斜率方向的演示，C(1)、C(200) 等绝对值不对应任何可行参数点。可行参数须同时满足 k≳a_t 与 a·rd_E≳k/2，推导见 37 号。')
para('')
para('读法要说清：κ̂=0.852<1 不是“拟合误差”，是方向性事实。S(m)/m 随 m 下降、S(m)/m²→0，说明累计代价严格亚线性——因为每步更便宜，而不是“恰好线性”。所以正确的表述是 S(m) ≤ m·C(1) 对所有 m 成立，即 κ≤1，且余量来自 ν 与 R 的单调下降，不来自任何相消。')
para('这也回答了“为什么这一条比相消硬一个档次”：相消要求把每一项估到常数级，稍有松动就失效；这里只需要符号。误差项再多、常数再粗，翻不了单调性。')

heading('5　守卫：两条 [quoted] 输入夹出的窗口')
para('上面的结论有两个前提，都不是定理，而是 §III.4 “Row by row” 的输入：(a) W≥0，等价于 w≥ς(j) 对所有 j≤m 成立，即 w≥[k+(2m−1)(t+1)]/2；(d) 端点界 w+a_t≤a·rd_E。两条一夹：')
formula('[k+(2m−1)(t+1)]/2 ≤ w ≤ a·rd_E − a_t')
para('即')
formula('m ≤ (1/2)·{[2(a·rd_E − a_t) − k]/(t+1) + 1}')
para('取 a·rd_E=2000、a_t=800、k=20、t=3，得 m≤298。这就是 κ=1 的窗口，宽度线性于 a·rd_E。加上端点界的另一半 0≤b_t≤W（源稿 4009–4010 行），上式收紧为 m ≤ (1/2)·{[2(a·rd_E−a_t−b_t)−k]/(t+1)+1}，同组数（b_t=40）得 m≤288。')
para('窗口的两种破法，后果完全不同。其一，(a) 破：若 w 随 j 增长而不封顶，则 W 不递减，ν₁ 随 j 线性增长，h(ν₁) 约为 j·log j，累计约 m²·log m，κ=2、θ=2/3。表 3 的反事实栏给的就是这个过渡形态（κ̂=1.214，因为常数项 h(a_t) 在 m≤200 里还占主导，尚未进入纯二次区）。其二，(d) 破：若 w+a_t 可以超过 a·rd_E，则 w 无上界，(a) 自动满足，但 a_t 与 w 的比例失控，C(j) 的常数项整体抬升，κ 仍是 1、只是常数变差。所以 κ 的开关只在 (a) 这一个符号上；(d) 管的是常数，(a) 管的是指数。')

heading('6　订正清单')
para('订正一（对 35 号 §7.2）。35 号 §7.2 末句“缺的不是整除侧，是大小侧的独立可计算性”，原语境是 BSD 那一栏：SelPOrder 没有闭式，只有 Bhargava–Shankar 的平均值，所以第 4 条在 BSD 侧根本不存在。把这句搬到 Alpöge 的 (M) 上是口径错置，而且方向相反。')
para('(M) 的大小侧是最完备的一块。源稿 §I.7 第 2 项：主项 ‖z^a‖²=a!，Ω 由 Kronecker 极限公式给死，Ω_E 换成根判别式版 (I.34)，其余线性项由 Siegel 质量公式与 Weyl 维数公式给，最后“After an exact cancellation of factorials, the total is M”（947–974 行）。(M) 真正缺的是存在性，不是可计算性。两句原文：§III.7 开头“Nothing in this section proves that the lattices and maps of the construction exist or have the stated properties”（5995–6014 行）；§I.7 开头构造与装配“are not begun”（896 行）。')
para('订正二（对上一轮口头判断）。上一轮说“阶 a_t 只依赖 t，j 只数次数”，据此推出“每个 j 一项、无交叉项，所以 κ=1”。前半句对，后半句的推理不完整：装配式 H = h_A + Σ_j (h_B,j − h_X,j) 确实逐层相加，但被加的每一项本身含 ς(j)、δ(j) 这两个随 j 线性变化的参数。κ=1 的真正理由是第 3 节的斜率差为 1，不是“逐层相加”这个形式。')
para('订正三（对 M1 分工）。M1 第 2 条（κ=1）在源稿口径下已经是引理级：给定 (a)(d)，它由斜率符号直接给出。所以第 2 条不该是主攻点；证明责任转移到 (d) 的几何来源（w+a_t≤a·rd_E 是“权重不超过阶”的端点约束，几何的，不是记账的），以及 (a) 的 W≥0。M1 四条重排为：第 2 条降为引理，第 1、3、4 条维持，第 2 条背后的 (a)(d) 升为待证项。')

heading('7　未核')
caption('表 4　未核清单')
table([
    ('项', '状态'),
    ('只用了 (III.65)(III.67)(III.69) 与输入 (a)(d)', '未用 §III.4 的 (E1)–(E7)、未用 §III.5 的整性'),
    ('(III.143) 中 C_h·f·N_m²·L_a 与 m³·L_sc 两项', '按被 b=exp(x^ε) 吸收处理，未逐项核；括号位置亦可读成在 Σ 外，两种读法结论不变（都 j-无关）'),
    ('Lean 侧 chain_coupled_bound、blockBound_of_fockJet', '是否实现同一组斜率，未核'),
    ('实测参数 k=20、t=3、w=1000', '为方便观测取的小值，非构造实际取值；结论只依赖斜率，不依赖取值'),
    ('窗口 m≤288（原 m≤298）', '随 a·rd_E、a_t、b_t、k、t 变，不是普适常数'),
], widths=[6.5, 9.0])

heading('8　证据索引')
caption('表 5　证据索引')
table([
    ('主题', '位置'),
    ('ς、W、δ 与度数公式', '源稿 (III.65)(III.67)，3949–3960 行'),
    ('输入 (a)–(e)', '源稿 3957–3983 行'),
    ('逐行比较界 (III.69)', '源稿 3994–3998 行'),
    ('h_B,j 与装配 H', '源稿 (III.143)(III.145)，6164–6168 行'),
    ('链界 (III.146)–(III.148)', '源稿 6179–6182 行'),
    ('(M) 的大小侧四项', '源稿 §I.7 第 2 项，947–974 行'),
    ('缺的是存在性', '源稿 896 行、5995–6014 行'),
    ('分离脚本与数据', '_probe_M1_jsep.py / .json / .png'),
    ('上一轮对象层否决', '_probe_M1_etatower.py / .json / .png，35 号 §7.5'),
], widths=[5.5, 10.0])

doc.save(OUT)
print('saved', OUT)