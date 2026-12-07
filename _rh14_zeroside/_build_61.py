# -*- coding: utf-8 -*-
"""生成 61 号 docx：Heegner 点下降到 3P"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\61_Heegner点下降到3P.docx'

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

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(8)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('61 号　Heegner 点下降到 3P')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('X₀(61)→E 的模参数化、坏素数递推的一处修正，以及 x = −1 的精确命中')
set_run_font(r, cn='楷体', size=12)

para('一句话：模参数化的数值管线跑通了，Heegner 点 φ(τ_H) 精确落在 x = −1，'
     '即 (−1, 2) 或 (−1, −1)。它不是 (1, −1)，而是 ±3P。'
     '这个 3 倍不是数值误差——NMAX 从 4000 到 16000，x 稳定在 −1 的十五位上——'
     '它是第一个真正触及 Gross–Zagier 本体的数字，同时也推翻了 60 号里“P₋₃ = ±P”的假设。')

heading('1　问题与路线')

para('60 号把解析侧封到 L 值与 K，剩下的两条是 Petersson 范数与 Heegner 点的几何确认。'
     '后者要的是坐标，不是恒等式：把 Δ = −3 的 CM 点经 X₀(61) → E 的模参数化送下去，'
     '看它落在 E(Q) 的哪一点上。这一步的意义是它第一次触到 GZ 的左边（ĥ(P_Δ)），'
     '而之前所有工作都在右边（L 值、范数比、常数 K）。')

para('路线是标准的五步：Heegner 点的 τ、E 的模参数 τ_E、周期格 Λ、模参数化的积分 ψ、Weierstrass ℘。'
     '每一步都不难，难在常数对齐。这一轮在其中一处踩了坑，值得记下来。')

heading('2　管线五步与一处实质修正')

para('第一步，Heegner 点。要 aτ² + bτ + c = 0、b² − 4ac = −3、61 | a。取 a = 61、b = 27、c = 3：'
     '27² − 4·61·3 = 729 − 732 = −3。于是')

formula('τ_H = (−27 + i√3) / 122，  |q| = e^(−2π√3/122) = 0.91465965')

para('它的 Re = −0.2213 落在 [−1/2, 1/2] 内，不需模变换。另一个解 b = 95 给出 τ = (27 + i√3)/122，'
     '是它的共轭分支，℘ 值相同（x 为实数）。')

para('第二步，τ_E。用 j 的 q 展开解 j(τ) = j_E。61a1 的 c₄ = 97、c₆ = −1009、Δ = −61，所以')

formula('j_E = c₄³/Δ = −912673/61 = −14961.85，  τ_E = 0.5 + 1.53759512993 i')

para('第三步，周期格。ω₁ = 6.13319314839（60 号已验证），Λ = ω₁·(Z + Zτ_E)。'
     'e₁ = −1.65163679093，e₂,₃ = 0.825818 ± 0.158413 i，δ = √(e₁−e₃)，k² = (e₂−e₃)/(e₁−e₃)。')

para('第四步，模参数化的积分。')

formula('ψ(τ) = ∫_{i∞}^τ 2πi f dτ = Σ aₙ qⁿ / n，  q = e^(2πiτ)')

para('第五步，℘。用 ℘(z) = e₃ + (e₁−e₃)/sn²(zδ, k²)。')

para('这里踩的坑值得单说。算 aₙ 时对所有素数都用了 Hecke 的三项递推'
     'a_{p^{k+1}} = a_p a_{p^k} − p a_{p^{k−1}}，这只对好素数成立。'
     '61 是非分裂乘性归约，它的局部因子是 (1 − a₆₁ p^(−s))⁻¹，因此 a_{61^j} = a₆₁^j，不能减 p。'
     '用错公式时 a_{61²} = 1 − 61 = −60，正确值是 1。')

para('这个错误对 z 的影响约 10⁻⁴（q⁶¹ = 0.0039，a₆₁/61 ≈ 0.016），'
     '但它是一个原则性的坑：以后凡是 61 | n 的项都要单独走分支。修正后 z 为')

formula('z = 0.387009914763 − 0.997205478384 i，  |z| = 1.0696707，  z/ω₁ = 0.063100885 − 0.162591566 i')

heading('3　结果：X = −11/12，x = −1')

para('把 z 代进 ℘，得到的是一个精确到十五位的有理数：')

formula('X = ℘(z) = −0.916666666666667 = −11/12')

para('这个 −11/12 不是近似的 −0.9 或 −0.92，是十五位全同的 −11/12。'
     '而 E 的短形式与 ℘ 的模型差一个平移：y² + xy = x³ − 2x + 1 令 y = v − x/2 得 '
     'v² = x³ + x²/4 − 2x + 1，再令 x = X − 1/12 消去 x² 项，得 X³ − 2.0208X + 1.1678。'
     '所以原坐标')

formula('x = X − 1/12 = −11/12 − 1/12 = −1')

para('x = −1 在 E 上：−1 + 2 + 1 = 2，而 y² − y = 2 给 y = 2 或 y = −1。'
     '两个点 (−1, 2) 与 (−1, −1) 互为逆元。')

para('稳定性检验：NMAX 取 4000、8000、12000、16000，x 全部是 −1.00000000000000，'
     'z 的前十二位一字不变。这说明 −11/12 不是级数截断的产物，是代数事实。')

caption('表 1　NMAX 稳定性')
table([
    ['NMAX', '℘(z)', 'x = X − 1/12'],
    ['4000', '−0.91666666666667', '−1.0000000000000'],
    ['8000', '−0.91666666666667', '−1.0000000000000'],
    ['12000', '−0.91666666666667', '−1.0000000000000'],
    ['16000', '−0.91666666666667', '−1.0000000000000'],
], widths=[3.2, 7.0, 6.4])

heading('4　它不是 (1, −1)，而是 ±3P')

para('P = (1, −1) 是生成元。用弦切算它的倍点：')

para('2P：P 处切线斜率 −2，切线与曲线的第三交点是 (0, 1)，取逆得 2P = (0, −1)。', indent=True)
para('3P = 2P + P：(0, −1) 与 (1, −1) 连线斜率 0，第三交点 x = −1，代回得 (−1, 2)。', indent=True)

para('所以 3P = (−1, 2)，而我们算出的 φ(τ_H) 正是 x = −1 的那一点。'
     '符号由 ℘′(z) 定，本轮未定，但无论哪一支，结论都是')

formula('φ(τ_H) = ±3P')

para('这一步的答案因此是明确的：不是 (1, −1)。用户问的那句话，回答是不。'
     '但“不是”本身有信息——它给出的不是拒绝，是一个倍数。')

heading('5　3 倍从哪里来')

para('三种可能，按可能性排序。')

para('第一种，GZ 的 P_Δ 不是原始 φ(τ_H)，而是某个商里的类。'
     'Heegner 下降的经典构造里，P_Δ 是 Heegner 除子的像在 E(Q)/cE(Q) 中的类，'
     'c 与类数、Tamagawa 数、局部指标有关。若 c = 3，则“原始像 3P、标准化后 P”是自洽的，'
     '而 A_{−3} = 1 记的是标准化之后的 c_Δ。这一支最省事，但需要把 c 的公式核对一遍。')

para('第二种，Manin 常数不是 1。φ*ω = c·2πi f dτ 里的 c 若是 3，则 ψ 应除以 3。'
     '但这一支经不起检验：把 z 除以 3 后 ℘ 给出约 24，不是 1。所以 c ≠ 3，排除。')

para('第三种，A 表的读法要重审。讲义给 A_{−3} = 1，若 P₋₃ = 3P，则 A 应记 9（因为 A_Δ = c_Δ²）。'
     '这一支意味着要么 A 表另有归一化，要么 A_{−3} 那一行被读错。')

para('本轮不能在这三者之间定案。能定的是：φ(τ_H) = ±3P 这个数值事实，'
     '以及“它不等于 ±P”这件事本身。')

heading('6　对 60 号预测的修正')

para('60 号 §6 写了一个预测：若 P₋₃ = ±P，则 ‖f‖² = 0.309842905502。'
     '那个预测的前提现在被推翻了。')

para('若 GZ 4.3 直接作用在 3P 上，ĥ(3P) = 9·0.079187731362 = 0.712689582258，于是')

formula('‖f‖² = √3 · L′(1) · L(−3,1) / (8π² · ĥ(3P)) = 0.0344269895')

para('与 60 号的 0.309842905502 差 9 倍，正好是 3²。这不是巧合，是同一个 3 的两次方。')

caption('表 2　P 与 3P 的两套数')
table([
    ['量', '若 P₋₃ = ±P', '若 P₋₃ = ±3P（本轮）'],
    ['ĥ(P₋₃)', '0.079187731362', '0.712689582258'],
    ['反解 ‖f‖²', '0.309842905502', '0.0344269895'],
    ['与 A_{−3}=1 的关系', '直接相容', '差 3 倍，需 §5 的解释'],
], widths=[4.4, 5.4, 6.0])

para('哪个 ‖f‖² 更可能是真的，有一个独立判据：量级。'
     'f = q − q² − 2q³ − …，‖f‖² 的主项是 ∫_{y>0.1} |q|² dxdy ≈ 1/(4π) ≈ 0.08。'
     '0.0344 在这个量级上，0.3098 大了近一个数量级。'
     '所以 3P 那一支在量级上更可信，60 号的 0.3098 应当视为被 3 倍因子污染的数。')

heading('7　剩下的一步')

para('模参数化的数值管线现在是通的：给定任何 τ，都能算出 φ(τ) 的坐标，且精度稳定。'
     '剩下的不是算法，是常数对齐，只有两条路能走。')

para('一，装 PARI/GP，用 ellheegner(E) 直接吐 P₋₃。它内部已经把 Manin 常数、'
     'cusp 起点、周期基全部对齐，一条命令给出答案，再与本轮的 ±3P 对照，就能定 §5 的三种解释哪一种。'
     '本轮环境没有 gp，也没有 cypari2，只有 sympy，做不了这件事。')

para('二，不装工具，手工定 Manin 常数：算 X₀(61) 的 H₁ 到 Λ 的整系数矩阵，'
     '取行列式即核大小，再与 φ 的度对比。这条路不需要外部库，但要写一串模符号的积分，'
     '工作量与上面五步相当。')

para('两条路都不改变已经拿到的事实：φ(τ_H) = ±3P，x = −1。'
     '下一轮若定下常数，60 号的 0.3098 会被替换成 0.0344 或它的 9 倍，'
     '而 K = 3.9888 不受影响（它只依赖 L 值，不依赖 ‖f‖²）。')

heading('8　结论')

para('一、Heegner 点 φ(τ_H) 的坐标已算出：x = −1，精确到十五位，NMAX 4000–16000 稳定。')
para('二、它不是 (1, −1)，是 ±3P。这是本轮最重要的一条。')
para('三、坏素数 61 的递推是 a_{61^j} = a₆₁^j，不能带 −p 项；这个坑已修。')
para('四、60 号的 ‖f‖² = 0.3098 建立在 P₋₃ = ±P 之上，现应改为 0.0344（3P 支）或待定。')
para('五、3 倍的来历未定，三种解释并存；用 PARI 的 ellheegner 或手工算 Manin 常数可定案。')
para('六、K = 3.9888 与 L 值不受影响，60 号的主结论仍然成立。')

para('一句总结：这一轮把“看它是不是 (1,−1)”这个问题真正做了，答案是“不是，是它的三倍”。'
     '这个答案比“是”更有用——它把 GZ 的左边从符号变成了一个带整数系数的具体点，'
     '剩下要做的只是把这个整数解释清楚。')

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(18)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('全文完')
set_run_font(r, cn='宋体', size=10.5)

doc.save(OUT)
print('saved', OUT)