# -*- coding: utf-8 -*-
"""生成 39 号 docx：lift 公式的算术——平块塔与 (d) 的定义性"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\39_lift公式的算术：平块塔与(d)的定义性.docx'
PNG = r'C:\proj2\_rh14_zeroside\_probe_M1_lift.png'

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


def tabnote(text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(3)
    pf.space_after = Pt(8)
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
            pf.space_before = Pt(2)
            pf.space_after = Pt(2)
            pf.line_spacing = 1.0
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if (i == 0 or j == 0) else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            set_run_font(r, cn='宋体', size=10.5, bold=(i == 0))
            if header and i == 0:
                shade(cell)
    return t


# ================= 正文 =================
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(18)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('39 号　lift 公式的算术：平块塔与 (d) 的定义性')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(12)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('源稿在 i≥k 一格是留白；σ 是被迫的；a_T、b_T 是展开式')
set_run_font(r, cn='楷体', size=12)

para('一句话：srcPar 在 i≥k 处的公式是整条链上唯一带算术的地方，它做的事只有一件——用一个长度为 t+1、和为 0 的半整数反阶梯把斜率 +1 的塔折成平台。折平之后剩下一个硬结论：块高每步至少降 2，这不需要任何额外假设。与此同时，(d) 的端点位置在 Lean 里根本不是假设，而是展开式；真正的承重墙是交错。附带一条撤稿：造数一做，38 号的 a_t + b_t ≥ 2k − 2 就不成立了（第 8 节订正四）。')

heading('1　定位：这一格源稿没写')
para('源稿的 (a) 只覆盖 1 ≤ i ≤ k（(III.67)，3960 行），(III.66) 的 x_i、y_i 也只在 1 ≤ i ≤ k 内有定义；(e) 对“前 k 个以外的核度数”只给一个上界假定：')
formula('The sum of the kernel degrees other than the first k is at most B.（3980–3983 行）')
para('也就是说，i ≥ k 在源稿里是一个假定的和，不是一个公式。Lean 的 srcPar（Numbers.lean:216–222）在这一格给出了显式公式。所以这里的性质要先判清楚。')
para('这是补构造，不是转录。36、37、38 号的结论都不经过这一格（它们只用 (III.65)(III.66)(III.67) 与 (b)(c)(d)(e)），因此不受影响。')

heading('2　公式，以及它为什么只有这一种')
para('记')
formula('ℓ = ⌊(i − k)/(t + 1)⌋，　r = (i − k) mod (t + 1) + 1 ∈ [1, t + 1]，')
formula('σ(r) = (t + 2 − 2r)/2 = (t + 2)/2 − r')
para('σ 取 t + 1 个值，从 t/2 一路降到 −t/2（t 奇，端点落在半整数），与块中心反对称，Σ σ(r) = 0。')
para('这不是一个可以随便挑的形状。设要求两条：块内等高、块内零和。等高迫使 σ(r) = C − r；零和迫使 (t + 1)C = (t + 1)(t + 2)/2，即 C = (t + 2)/2。两条约束把公式钉死，没有第二种选择。')

heading('3　折平：r 精确抵消')
para('把 σ 代进 nu（Numbers.lean:224），其中 i = k + ℓ(t + 1) + (r − 1)：')
formula('ν(i) = −e_ℓ + [ (t + 2)/2 − r ] + [ i + (1 − N(j−1) − N(j))/2 ]')
para('r 与 −σ 里的 r 同号相消，于是每块 t + 1 列取同一个值：')
formula('ν|₍block ℓ₎ = −e_ℓ + w − [N(j−1) + N(j)]/2 + k + (t + 3)/2 + ℓ(t + 1) − 1')
para('每块 t + 1 列取同一个值。实测取 Ranks 全约束可行的参数 k = 8、m = 4、t = 17、ord = 3（322 组可行组合之一），j = 3：')

caption('表 1　块结构实测（_probe_M1_lift.py）')
table([
    ('量', '值'),
    ('列数 N(j−1)', '44 = 8 + 2 × 18'),
    ('前 k 列', '75, 73, 69, 65, 61, 57, 53, 47（严格递减）'),
    ('块 0（i = 8..25，18 列）', '恒 46'),
    ('块 1（i = 26..43）', '恒 44'),
    ('块间落差（实测 / 公式）', '−2 ／ (t+1) − (e_{ℓ+1} − e_ℓ) = 18 − 20'),
], widths=[7.0, 8.5])

para('所以 σ 的作用不是装饰：它把一条斜率 +1 的序列折成平台。图 1 左把两条线画在一起——去掉 σ 之后就是那条虚线。')

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.first_line_indent = Pt(0)
p.paragraph_format.space_before = Pt(6)
p.paragraph_format.space_after = Pt(2)
p.paragraph_format.keep_with_next = True
p.add_run().add_picture(PNG, width=Cm(15.5))

caption('图 1　左：nu(i) 的平块与去掉 σ 后的斜塔；右：块高每步下降 (t+1) − Δe，虚线为受 j ≤ m 限制不可达的外推')

heading('4　唯一的新硬结论：块高每步至少降 2')
para('这一步不需要任何额外假设，只用 HCParam 的两条 gap（Params.lean:61–63）：')
formula('e_ℓ − b_ℓ ≥ (t + 3)/2，　b_{ℓ+1} − e_ℓ ≥ (t + 3)/2　⟹　e_{ℓ+1} − e_ℓ ≥ t + 3')
para('代入块高差的公式：')
formula('ΔP = (t + 1) − (e_{ℓ+1} − e_ℓ) ≤ (t + 1) − (t + 3) = −2')
para('于是 A⁺ 侧、由 b/e 塔贡献的那部分是“m 块、每块宽 t + 1、块高严格降 ≥ 2”的矩形塔（图 1 右）。这个引理在 Lean 里没有找到，属于可以补的一条。')

heading('5　(d) 在 Lean 里是定义，不是假设')
para('Numbers.lean:247–251 直接写')
formula('a_T := u₀ − (k − 1)/2，　b_T := −u_{k−1} − (k − 1)/2')
para('于是 RowsOriginTop（TheoremDivIneqRowsShift.lean:117）里那两条 u 0 = aT + (k−1)/2 与 u last = −bT − (k−1)/2，就是展开式，信息量为零。端点位置在 Lean 里既不可证也不需要证。')
para('那么 (d) 的承重墙在哪？在 HCParam 的交错与 gap 上：u_gt_v、v_gt_u、u_last_gt、gap_be、gap_eb，外加 Ranks 的 m_add_three_le_k。(d) 的承重墙是交错，不是端点。')
para('按 Lean 自己的行公式，两端各抬一次：')
formula('x₀ = a_T + k/2，　x_{k−1} = −b_T + k/2　⟹　x₀ − x_{k−1} = a_T + b_T')
para('跨度不变。但“跨度不变”不等于“跨度有下界”：38 号从这个跨度上抽出的 2k − 2 是错的，见第 8 节订正四。')

heading('6　i < k 段也不是裸数据')
para('uW（Numbers.lean:211–214）：')
formula('uW_i = u₀（i = 0）；　v_{i−1} − 1/2 − δ_{i−1}Δ（1 ≤ i ≤ k−2）；　u_{k−1}（i = k−1）')
para('所以送进 ν 的不是 u 链，是交错链')
formula('u₀，v₀ − 1/2，v₁ − 1/2，…，v_{k−2} − 1/2，u_{k−1}')
para('那个 −1/2 不是修饰：它把 v 的整数换成半整数，好让 u_{i+1} < v_i 升级为 u_{i+1} ≤ v_i − 1/2，从而交错链严格。实测前 k 列 75, 73, 69, 65, 61, 57, 53, 47，严格递减。')
para('由此得到一个必须订正的口径：Lean 的 ν 与源稿的 ν 不是同一个对象。差是')
formula('ν^Lean − ν^paper = (uW_i − u_{i+1}) + k/2')
para('只在 i = 0 与 i = k − 1（uW 退回 u）时才是常数 k/2，中段还多出 uW − u 那一项。按本组数据实测，中段差为 k/2 + 2 = 6。')

heading('7　额外行与额外核度数之间没有配平')
para('源稿把“额外”整体打包成 B，Lean 把它展开成块塔。两者之间没有任何不等式衔接。取上节同一组参数（b₀ = 8 恰为下界 −b₀ < u_{k−1} 的等号），j = 2 时第 9 行与第 10 个核度数出现')
formula('R₉ = 63 < ν₁₀ = 64')
para('这一区在源稿里根本没有陈述（源稿只要求 1 ≤ i < k，即 0 基的 i ≤ k − 2），因此不构成矛盾；但它说明一点：B 这个量在 Lean 侧是自由的，块塔与额外行之间没有约束把它们咬住。把 b₀ 往负方向推可以把这个失配消掉，所以它是参数选择问题，不是逻辑矛盾——但正因为可以自由消除，它不承载任何信息。')

heading('8　订正清单')
para('订正一（对上一轮）。上一轮说“ν 差 k/2，两端同抬、跨度不变”。后半句对，前半句只在端点对：差是 (uW_i − u_{i+1}) + k/2，中段不是常数。跨度不变的结论不受影响，因为 uW 在两端退回 u。')
para('订正二（对上一轮）。上一轮说 srcPar 的 i < k 段是“裸数据、无公式”。错：那里是 uW 的交错链，−1/2 与 δΔ 都是实打实的算术。')
para('订正三（对 38 号附注）。38 号关于归一化的附注要加一句：两端同抬 k/2、中段差另一项；跨度结论只在两端读取。')
para('订正四（对 38 号第 5 节，撤稿）。a_t + b_t ≥ 2k − 2 不成立。造数给出反例，且反例是唯一的最小解：')
formula('u_i = (k + 1 − 2i)/2，　v_i = (k − 2i)/2　⟹　x_i = y_i ≡ 0，　a_t = b_t = 0')
para('这组数就是 (III.66) 的两个移位函数本身，它满足 Ranks 全部不等式、HCParam 全部九条与 (a)–(e) 全部条款（_probe_M1_instance.py）。正确的关系是恒等式而非不等式：')
formula('a_t + b_t = x₁ − x_k = Σ_{i=1}^{k−1} (g_i + h_i) − (k − 1)，　g_i = u_i − v_i，h_i = v_i − u_{i+1}')
para('每个间隙 g_i、h_i ≥ 1/2（半整数与整数之差），故右端 ≥ 0，且取等当且仅当全部间隙取最小 1/2。38 号把“每条链差 ≥ 0”偷换成了“每条链差 ≥ 1”，等价于额外假设全部间隙 ≥ 3/2——源稿没有这条。')
para('后果：38 号第 6 节的强弱阈值对照作废，×4 那张表没有对象。37 号那条 a·rd_E ≥ k/2 不受影响且更强，因为它走的是另一条路：a·rd_E ≥ w + a_t ≥ w ≥ ς ≥ k/2，只用 (a) 的 W ≥ 0、(d) 的 a_t ≥ 0 与 (e)，根本不经过 (b)(c)。所以现在只有版本，没有强弱之分。')

heading('9　未核')

caption('表 2　未核清单')
table([
    ('项', '状态'),
    ('块高降 ≥ 2 这条引理在 Lean 里是否已存在', '未逐文件检索；至少在 Numbers.lean 与 NumbersLemmas.lean 中未见'),
    ('交错链 uW 与源稿 u 链的语义对应', '源稿没有 uW 这一层；Lean 为何弃 u 而用交错链，没有注释说明，未核'),
    ('块塔的块数上限', 'sigW j = (k+j−1, m−j) 要求 j ≤ m 才能非负，故块数 < m；是否与源稿 B = m(t+1)η 相容，未核'),
    ('额外行与块塔的配平', '见第 7 节，缺口可自由消除，是否应补一条约束，未核'),
    ('38 号第 5 节的其余部分', '撤稿只针对 2k − 2；(E1)(E2) 作为下游的定位不受影响，5 节之前的推导未逐行复查'),
], widths=[6.7, 8.8])

heading('10　证据索引')

caption('表 3　证据索引')
table([
    ('主题', '位置'),
    ('uW', 'Numbers.lean:211–214'),
    ('srcPar', 'Numbers.lean:216–222'),
    ('nu', 'Numbers.lean:224–225'),
    ('aT、bT', 'Numbers.lean:247–251'),
    ('HCParam 的九条约束', 'Params.lean:50–69'),
    ('Ranks 的十条不等式', 'Params.lean:6–22'),
    ('N j、nV、sigW', 'Params.lean:34–46'),
    ('RowsOriginTop 的假设清单', 'TheoremDivIneqRowsShift.lean:117–127'),
    ('x_i ≥ y_i ≥ x_{i+1}（弱不等式）', '源稿 3987–3988 行'),
    ('(a) 只覆盖 1 ≤ i ≤ k', '源稿 3957–3962 行'),
    ('“≤ B” 的留白', '源稿 3980–3983 行'),
    ('造数与反例', '_probe_M1_instance.py / .json'),
    ('平块塔', '_probe_M1_lift.py / .json / .png'),
    ('额外行失配', '_probe_M1_rows_extra.py'),
], widths=[5.5, 10.0])

doc.save(OUT)
print('saved', OUT)