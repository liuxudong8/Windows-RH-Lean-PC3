# -*- coding: utf-8 -*-
"""生成 57 号 docx：1.82 不是 Λ"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\57_一点八二不是Lambda.docx'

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
r = p.add_run('57 号　1.82 不是 Λ')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('一次判据伪影的定位，以及判据该换成什么')
set_run_font(r, cn='楷体', size=12)

para('一句话：56 号的 t* = 1.82 与 λ = 0.455 作废。三条独立证据指向同一个结论——'
     '1.82 不是零点离开实轴的位置，是围道半径 R = 12 被 γ₁(t) 追上的位置。'
     '零点在 t ∈ [0, 3] 上一直在实轴上，只是向原点压缩。'
     '这一轮的价值不在那个数，而在定位了判据的几何墙，并把它换掉。')

heading('1　问题：56 号自己记下的疑点')

para('56 号给出 t* = 1.82，换算 λ = 0.455，对上界 0.22 超 2.07 倍。'
     '同一份文档的 §9 第三条记了一个疑点：最小主元在 t = 1.85 突然翻负，'
     '而 de Bruijn 的定理说 λ 增大使零点更实，两者冲突。')

para('当时把这条疑点归为“边界的物理身份存疑”，留待后查。本文就是后查的结果，'
     '而答案比“存疑”更彻底：那个边界根本不存在。')

para('判断依据是三条互不依赖的证据：直接求零点的虚部、围道半径与零点的几何关系、以及判据自身的裕度。'
     '三条指向同一处，而这一处与零点是否在实轴上无关。')

heading('2　证据一：直接求零点，全部在实轴上')

para('绕开 Hankel，直接求 H_t 的复零点。函数与导数都是解析的：')

formula('H_t(z) = 4∫_0^2.5 e^(tu²)Φ(u)cos(zu)du，　H_t′(z) = −4∫_0^2.5 e^(tu²)Φ(u)·u·sin(zu)du', size=11)

para('在复 z 上用 Newton 迭代（40 位，收敛判据 10⁻²²），从 t = 0 的 γ_k 出发做 t-continuation，'
     '每步用上一步的解作初值。t 网格从 0 到 3.0，共 20 个点，跟 12 个零点。')

para('结果是：全部 12 个零点在所有 20 个 t 上，虚部都是严格的 0。'
     '最大 |Im| 在整个 (t, k) 网格上是 0.000×10⁰。')

para('零点确实在动，但方向是向原点压缩，不是离开实轴。表 1 列出六个 t 下的位置。')

caption('表 1　H_t 前八个零点随 t 的移动（虚部全为 0）', keep=True)
table([
    ('t', 'γ₁', 'γ₂', 'γ₄', 'γ₈'),
    ('0.0', '14.134725', '21.022040', '30.424876', '43.327073'),
    ('1.0', '12.993691', '19.567530', '28.688754', '42.254528'),
    ('1.5', '12.437552', '18.877546', '27.909457', '41.641159'),
    ('1.8', '12.108739', '18.474227', '27.461273', '41.261042'),
    ('2.0', '11.891621', '18.209582', '27.169386', '41.004382'),
    ('3.0', '10.832205', '16.934203', '25.778643', '39.703677'),
], widths=[1.8, 4.2, 4.2, 4.2, 4.2], aligns=[C, R, R, R, R], font=9)

para('压缩不均匀：到 t = 3 时，γ₁ 缩到 0.766 倍，γ₂ 到 0.805，γ₄ 到 0.847，γ₈ 到 0.916。'
     '低阶压得多，高阶几乎不动。')

para('这个不均匀性有一个独立的自洽检验。归一化矩的极限 m_j → 1/Σ(γ₁/γ_k)²，'
     '实测从 t = 0 的 0.2166 涨到 t = 3 的 0.2797。因为 γ₁ 相对其他零点变小，'
     '比值 γ₁/γ_k 整体变小，分母变小，极限上升。方向与幅度都对。')

para('一条需要记下的失败：t = 3.0 时第 12 个零点从 t = 2.5 的 52.52 跳到 54.62，'
     '不降反升。这是 continuation 在高阶失效——零点间距变小，Newton 的吸引域重叠，跳到了邻根。'
     '前 8 个零点在所有 t 上稳定，第 9 到 12 个在 t ≤ 2.0 稳定。所以“虚部全零”这个结论在后 4 个零点上只覆盖到 t = 2。')

heading('3　证据二：围道被 γ₁(t) 追上')

para('56 号那条围道的半径是 R = 12。而 γ₁(t) 单调下降，在 t = 1.89997 时正好等于 12。')

para('这不是一个可以忽略的巧合。围道要求 log H_t 在 |z| = R 上单值解析，这需要 R 小于最近的零点。'
     't = 1.85 时 γ₁ = 12.054，R/γ₁ = 0.9955——圆上有一个零点只差半个百分点。'
     '此时 log|H_t| 在 θ = 0 附近有一个极深的凹陷，梯形求积在这一点上崩掉；'
     't = 1.90 时零点进入圆内，log 变成多值，p_j 彻底失去意义。')

para('把 56 号的数据按这个比值重排，塌陷的形状非常整齐（表 2）。')

caption('表 2　配置 C 下最小主元与 R/γ₁ 的关系（R = 12，y₁ = y₁(t)）', keep=True)
table([
    ('t', 'γ₁', 'R/γ₁', '最小主元'),
    ('0.00', '14.134725', '0.849', '+8.29 × 10⁻¹³'),
    ('1.50', '12.437552', '0.965', '+1.31 × 10⁻¹³'),
    ('1.70', '12.217929', '0.982', '+1.00 × 10⁻¹³'),
    ('1.80', '12.108739', '0.991', '+9.24 × 10⁻¹⁴'),
    ('1.85', '12.054301', '0.996', '−4.29 × 10⁻¹²'),
], widths=[1.8, 3.8, 2.8, 5.0], aligns=[C, R, R, R], font=9)

para('最小主元随 R/γ₁ → 1 单调塌陷，到 0.996 翻负。整条曲线没有一个台阶、没有一个局部结构，'
     '就是几何比值在推动。所以 1.82（R/γ₁ = 0.993）落在塌陷的过渡带上，'
     '它标的是“围道快要贴上了”，不是“零点快要离轴了”。')

para('顺带说明为什么 1.82 与 1.85 差得这么小却判定相反：过渡带本身就很窄。'
     '一个数落在这条带上的位置，由 M = 2048 的截断误差与近奇点的距离共同决定，'
     '两者都不是物理量。')

heading('4　证据三：判据本身没有余量')

para('第三条证据不需要围道。直接拿 500 个已知零点（γ_max = 811.18）算幂和 p_j = Σ γ_k^(−2j)，'
     '按同一口径组 Hankel，看正确情形下的最小主元是多少。')

caption('表 3　用已知零点直接构造的 Hankel（N = 8，15 个矩）', keep=True)
table([
    ('零点数', 'm₁', 'm_j 极限', '最小主元'),
    ('13', '0.503585', '0.345869', '1.41 × 10⁻¹⁴'),
    ('50', '0.399680', '0.270309', '1.57 × 10⁻¹³'),
    ('200', '0.352876', '0.238287', '2.46 × 10⁻¹³'),
    ('500', '0.338247', '0.228389', '2.60 × 10⁻¹³'),
], widths=[2.6, 4.4, 4.4, 4.6], aligns=[C, R, R, R], font=9)

para('正确情形的最小主元只有 2.6 × 10⁻¹³。也就是说 8 阶 Hankel 天然近奇异，裕度只有 10⁻¹³ 量级——'
     '而围道误差正好也在这个量级。判据没有判别力余量，符号翻转只是时间问题，不是事件。')

para('表 3 还暴露了另一件事：m₁ 随零点数增加仍在下降（0.504 → 0.338），'
     '围道给的是 0.3214，比 500 个零点还低 5%。这 5% 是 γ > 811 的尾部贡献，'
     '说明这个判据的“输入”本身需要一个无穷和，而任何有限截断都会带来同量级的偏差。'
     '裕度 10⁻¹³ 与截断偏差 5% 放在一起，这个判据在 N = 8 上不可能有判别力。')

heading('5　y₁ 硬编码：放大器，不是根因')

para('60k 脚本里有一个硬编码的 Y1 = 0.005005244，等于 1/γ₁²，取自 t = 0。'
     '而 t = 1.85 时 γ₁ = 12.054，y₁ 应为 0.006882，相差 1.375 倍。')

para('归一化口径是 m_j = p_(j+1)/(p₁·y₁^j)，用错 y₁ 会把第 j 阶矩乘上 (1/1.375)^j = 0.727^j，'
     '到 j = 14 就是 0.014。Hankel 的右下角被压掉 98.6%，必然不定。')

para('但这只是放大器。把 y₁ 换成 y₁(t) 重跑（配置 C），t = 1.85 的最小主元从 −3.70 × 10⁻¹⁰ 改善到 −4.29 × 10⁻¹²，'
     '好了 86 倍，符号没变。所以根因不是 y₁。')

caption('表 4　三个配置的对照', keep=True)
table([
    ('t', 'A：R = 12，y₁ 固定', 'B：R = 8，y₁(t)', 'C：R = 12，y₁(t)'),
    ('0.00', '+8.29 × 10⁻¹³', '−1.30 × 10⁻⁷', '+8.29 × 10⁻¹³'),
    ('1.50', '+4.70 × 10⁻¹²', '−1.89 × 10⁻⁹', '+1.31 × 10⁻¹³'),
    ('1.80', '+7.03 × 10⁻¹²', '−4.30 × 10⁻¹⁰', '+9.24 × 10⁻¹⁴'),
    ('1.85', '−3.70 × 10⁻¹⁰', '−4.43 × 10⁻¹⁰', '−4.29 × 10⁻¹²'),
    ('3.00', '—', '+7.54 × 10⁻¹²', '—'),
], widths=[1.8, 4.8, 4.4, 4.4], aligns=[C, R, R, R], font=9)

para('表 4 里 B 那一列值得单看：R = 8 全程不定，唯独 t = 3.0 变成正定。'
     '原因不是判据变好了，是 p₁₄ 变大了——γ₁ 从 14.13 降到 10.83，'
     'p₁₄ ~ γ₁^(−28) 从 6 × 10⁻³³ 涨到 8.5 × 10⁻³⁰，涨了 1400 倍，'
     '而噪声不变，信噪比因此改善三个数量级。')

heading('6　R 的困境：这个判据的几何墙')

para('把上面几节合起来，可以看到一个双向夹逼，而它是这个判据的固有性质。')

para('一端是精度：p_j = −j·R^(−2j)·c_j，R 越小，R^(−2j) 这个放大因子越大，矩的绝对误差被成倍放大。'
     'R = 8 时 R^(−28) = 5.2 × 10⁻²⁶，比 R = 12 时的 1.5 × 10⁻³¹ 大了五个半量级，所以 t = 0 直接崩。', indent=True)

para('另一端是几何：R 必须小于最近的零点。t 增大时 γ₁(t) 单调下降，上界随之下降。', indent=True)

para('两端反向移动：R 的下界由 p_j 的大小（即 γ₁）决定，随 t 增大而放松；R 的上界也由 γ₁ 决定，随 t 增大而收紧。'
     '净效果是存在一个 t 上限，超过它就没有可用的 R。1.82 是这个上限的一个测度，'
     '而它测的是判据的可达性，不是 Λ。')

para('这不是“换个参数就能修”的问题。修的方向只有两条：把 N 降下来（减少需要的矩，但减少可分辨的零点），'
     '或者换掉判据本身。前者在 53 号已经算过代价——N = 8 需要 33 位，N 再降就没有信息。')

heading('7　判据换向：从矩的正定性到零点的虚部')

para('既然 Hankel 这条路有两个固有限制（裕度 10⁻¹³、围道半径被零点夹住），就应当问：'
     '要判定“零点是否全实”，有没有不需要矩的做法。')

para('有，就是第 2 节用的那个：直接求 H_t 的零点，看虚部。它的成本与性质都和 Hankel 完全不同。')

para('成本：每个零点一次 Newton，40 位下约 1 秒（800 个 GL 节点，每次求值 800 项）。'
     '12 个零点、20 个 t，全网格 27 秒跑完。Hankel 路线是每个 t 35 秒，且要 35 位以上。')

para('性质：Hankel 不定只说明“某个东西不对”，不告诉你哪个零点、在哪个 t。'
     '追虚部直接给出“第 k 个零点在 t = t₀ 处 Im 变成 3 × 10⁻⁵”这样的句子，可定位、可复查。')

para('代价：只覆盖被追踪的那些零点。Hankel 在 N = 8 时实际覆盖约 7 个零点，'
     '而追虚部可以覆盖任意多个（只要初值跟得上），这一点反而更强。'
     '真正缺的是“全实”的完备性——追踪 12 个零点不能证明第 13 个也在实轴上。')

para('所以换向不是无损的，但方向明确：把主判据从“矩的半正定”换成“零点的虚部”，'
     'Hankel 降级为辅助校验（只在其裕度允许的范围内用）。')

heading('8　即使 1.82 为真，它也没有用')

para('这一条独立于前面的技术判断，值得单独写下来。')

para('1.82 换算出的 λ 是 0.455（56 号的口径）或 7.28（若 u 因子方向相反，见 §10）。'
     '两种都不小于 Polymath15 的 0.22。也就是说，就算 1.82 完全正确，它给出的也是一个比已知结果更差的上界，'
     '在 Λ 这条线上不构成任何进展。')

para('反过来，要构成进展必须 λ < 0.22。而 1.82 这个数恰好落在判据最困难的区间——'
     '围道被逼到贴着零点、p_j 最小、信噪比最差。')

para('真正有利的区间在另一端：t 越接近 0，γ₁ 越大，p_j 越小但 R^(−2j) 的放大倍数也越小，'
     '且围道可以取得很宽。t ∈ [0, 0.9] 是这套工具最舒服的地方，也是唯一可能给出 λ < 0.22 的地方。'
     '而 56 号把力气全花在了 1.8 附近。')

para('这是本轮除了伪影之外第二个要记的教训：判据的可达性随 t 单调恶化，而 Λ 的有用区间在 t 小时。'
     '方向恰好相反。')

heading('9　判词')

para('七句。')

para('一，1.82 不是 Λ。它是围道半径 R = 12 被 γ₁(t) 追上的位置（t = 1.89997 时 γ₁ = 12），'
     '最小主元沿 R/γ₁ → 1 单调塌陷，收敛到翻负，全程没有物理结构。', indent=True)

para('二，零点在 t ∈ [0, 3] 上全部留在实轴上。12 个零点、20 个 t，最大 |Im| 严格为 0（40 位）。', indent=True)

para('三，零点随 t 向原点压缩，且不均匀：γ₁ 缩到 0.766 倍，γ₈ 只到 0.916。'
     '归一化矩的极限从 0.2166 涨到 0.2797，与此自洽。', indent=True)

para('四，y₁ 硬编码是放大器（86 倍），不是根因。改正之后符号不变。', indent=True)

para('五，这个判据有两个固有限制：Hankel 天然裕度只有 2.6 × 10⁻¹³（N = 8，15 个矩）；'
     '围道半径被最近零点上下夹逼，而那个零点随 t 单调逼近。两限制叠加，给出一个 t 上限。', indent=True)

para('六，判据应当换向：主判据改成直接追零点虚部（1 秒/零点，可定位到具体零点与具体 t），'
     'Hankel 降为辅助校验。', indent=True)

para('七，即使 1.82 为真也不构成进展：λ = 0.455 > 0.22，是更差的上界。有用区间在 t 接近 0 的一端，'
     '而 56 号把力气花在了相反的一端。', indent=True)

heading('10　未核')

para('五条。')

para('一，零点只追到第 12 个，第 13 个及以后没追。t = 3 时第 12 个已经追踪失败（52.52 → 54.62），'
     '所以“虚部全零”在 k ≥ 9 上只覆盖到 t ≤ 2.0。', indent=True)

para('二，自适应半径（例如 R = 0.8·γ₁(t)）没有试。理论上它能把 R/γ₁ 固定在 0.8，避开塌陷，'
     '代价是 R 随 t 变小、精度随 t 下降。是否可行没有算。', indent=True)

para('三，56 号 §6 的 u 因子方向需要复核。56 号写“u_mine = u_std/2，故 λ = t/4”，'
     '但 Φ_mine(u) = Φ_std(u/2) 逐项对比的直接含义是 u_mine = 2·u_std（mine 的尺度大两倍），'
     '那样 λ = 4t，λ* = 7.28 而非 0.455。两种写法差 16 倍，本文没有独立裁定。'
     't = 0 的归一只定死了 H₀ = Ξ/2，定不死 λ 的换算。', indent=True)

para('四，判据换向之后，Λ 的数值上界没有重算。要给出可比较的数，需要在 t ∈ [0, 0.9] 上'
     '用追虚部的方法做细扫（步长 0.01），看是否有 Im ≠ 0。这一项没做。', indent=True)

para('五，“Im 严格为 0”是在 40 位精度、收敛判据 10⁻²² 下得到的结果。'
     '若某个零点的虚部是 10⁻²⁵ 量级，这个精度检测不到。绝对意义上的“实”没有验证，只验证到 10⁻²²。', indent=True)

para('支撑材料：_probe_61_identity.py（复零点 Newton 与 continuation，输出 _probe_61_complex.json、'
     '_probe_61_sign.json）、_probe_62_y1.py 与 _probe_62b_y1.py（配置 B 与 C 的对照，'
     '输出 _probe_62_y1.json、_probe_62b_y1.json）、_probe_63_mref.py（用 500 个零点构造参照 Hankel）、'
     '以及 56 号引用的 _probe_60k_t.py（R = 12，y₁ 固定）。')

doc.save(OUT)
print('saved', OUT)