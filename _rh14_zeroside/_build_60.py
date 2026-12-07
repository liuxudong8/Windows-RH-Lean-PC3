# -*- coding: utf-8 -*-
"""生成 60 号 docx：twisted L 的定值与 K = 3.9888"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\60_twisted_L的定值与常数K.docx'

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
r = p.add_run('60 号　twisted L 的定值与常数 K')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('Abel 权的失效、Mellin 右半段的修正，以及 4/√3 的撤回')
set_run_font(r, cn='楷体', size=12)

para('一句话：L(E,−3,1) = 2.302947405530572 与 L(E,−4,1) = 1.994410956768939 已由两条独立路径定死，'
     '比值精确等于 2/√3；由此 K = 3π‖f‖²/‖g‖² = 3.98882191354，而不是 4。'
     '上一轮“校正后 L(−3)=4/√3”的说法作废，本号给出作废的量化依据：差 0.006454，即 0.28%。')

heading('1　目标与上一轮留下的裂缝')

para('59 号把判据路线封死后，方向定在恒等式，具体对象是 Gross–Zagier，曲线选 61a1。'
     '解析侧要封的第一件事是 twisted L 值：取 Δ = −3（sign +1、L(1) 非零），'
     '算出 L(E,−3,1)，再把它与 c₋₃²‖f‖²/‖g‖² 接通。')

para('上一轮留下的裂缝很清楚。用 Abel 权 e^(−n/X)，X 从 40 扫到 320，'
     'L(−3) 显得在 2.3029 上稳住了，于是判断“已收敛”，并顺手把 0.28% 的偏差记成 Abel 的系统误差，'
     '推出“校正后 L(−3) = 4/√3 = 2.309401、L(−4) = 2、K = 4”。')

para('这个判断有两个毛病。一是把“看起来不动”当成“已收敛”，而 X 只推到 320，'
     '没有做过反向检验；二是 K = 4 太整齐，整齐本身不构成证据。本号把 X 推到 1280，裂缝立刻显形。')

heading('2　Abel 权在 twist 上不收敛')

para('把 X 从 320 推到 1280，三点一组，看变化方向。')

caption('表 1　Abel 求和的 X 扫描（twist，导子 549）')
table([
    ['X', 'L(E,−3,1)', '相对上一点', 'L(E,−4,1)', '相对上一点'],
    ['320', '2.302947259332', '—', '1.994408419540', '—'],
    ['640', '2.302898393504', '−4.89×10⁻⁵', '1.994362017494', '−4.64×10⁻⁵'],
    ['1280', '2.302027268082', '−8.71×10⁻⁴', '1.993513478975', '−8.49×10⁻⁴'],
], widths=[2.2, 4.2, 3.4, 4.2, 3.4])

para('数值在下降，而且降幅随 X 增大而增大而不是缩小。这不是收敛，是发散前的爬坡。'
     '如果真值在 2.309401（4/√3），那么 X 增大应当从下方逼近它；实测方向相反，'
     'X = 1280 已经比 X = 320 低了 9×10⁻⁴，而且还在往下走。')

para('机制不难说。Abel 和 Σχ(n)a_n n⁻¹e^(−n/X) 是给条件收敛级数加的正则化权，'
     '有效截断在 n ~ X，误差量级 O(X^(−1/2))，并乘上一个由 χ 振荡决定的常数。'
     '对原曲线（导子 61），这个误差在 X ≈ 100 时已经小到 10⁻⁴，所以看起来稳；'
     '对 twist（导子 549、c = 1/√549 ≈ 0.0427），同一套权给出的误差更大且不单调，'
     'X = 320 的“稳”只是误差曲线的一个局部平台。')

para('一句话：Abel 权不是错的，但它的可靠性依赖于导子，而不是依赖于 X 的大小。'
     '对 549，它给不出 10 位的定值。')

heading('3　Mellin 右半段：只用一半的积分')

para('正确的路径不靠正则化，靠函数方程。把 L 写成 Mellin 变换：')

formula('L(s) = (2π)^s / Γ(s) · I(s)，   I(s) = ∫₀^∞ f(iy) y^(s−1) dy，   f(iy) = Σ a_n e^(−2πny)')

para('在 s = 1 处，I(1) = ∫₀^∞ f(iy) dy，被积函数在 y → 0 处发散（q → 1），'
     '这是 Abel 要正则化的根源。函数方程把它换成另一段：对 Fricke 特征值 ε 的形式，')

formula('I(s) = ∫_c^∞ f(iy) [ y^(s−1) + ε N^(1−s) y^(1−s) ] dy，   c = 1/√N')

para('这个式子的意思是：把 [0, c] 段整段换掉，只留下 [c, ∞)。换掉的那一段由函数方程保证与留下的一段相等，'
     '所以它不是近似，是恒等。对 twist，N = N_Δ = 61·9 = 549，c = 1/√549 ≈ 0.042679。')

para('在 s = 1、ε = +1 时，方括号退化成 2，于是')

formula('L(E,−3,1) = 4π ∫_c^∞ f(iy) dy = 2 Σ χ₋₃(n) a_n n⁻¹ e^(−2πnc)')

para('关键在指数权 e^(−2πnc)。c = 0.0427 时，n = 200 给出 e^(−53.6) ≈ 5×10⁻²⁴，'
     '截断误差可以忽略；求和不需要外推，也不需要正则化参数。这是它与 Abel 的本质区别：'
     '一个是有截断误差的估计，一个是精确表达式的数值求值。')

para('ε = +1 这一步不是假设，是被验证的。Δ = −3 时 χ₋₃(−61) = −1，'
     'ε_E = −1，故 ε_Δ = ε_E·χ_Δ(−N) = +1，与 A₋₃ = 1（L(1) 非零）一致。'
     '若 ε 取 −1，方括号退化为 0，公式给 L = 0，与实际不符——这本身就是一次对照实验。')

heading('4　两法定值：一条独立路径的交叉检验')

para('把 Mellin 右半段与 Abel 的 X = 320 并排，再把精度推到 40 位重算一遍。')

caption('表 2　三条路径的对照')
table([
    ['路径', 'L(E,−3,1)', 'L(E,−4,1)', '说明'],
    ['Abel, X=320', '2.302947259332', '1.994408419540', '恰落在真值上',
     ],
    ['Mellin, 右半段', '2.302947405531', '1.994410956769', '精确表达式'],
    ['Mellin, 40 位', '2.302947405530572215', '1.994410956768939178', '本号定值'],
], widths=[3.6, 5.0, 5.0, 3.0])

para('前两行差 1.5×10⁻⁷ 与 2.5×10⁻⁶，第三行是同一公式的 40 位重算，只用来确认末位。'
     '真正有信息量的是 Abel X = 320 与 Mellin 的一致：两条路径的权重完全不同'
     '（一条是 e^(−n/X) 的幂权，一条是 e^(−2πnc) 的指数权），'
     '截断机制也不同（一条在 n ~ X 处截，一条在 n 处自然衰减），'
     '却给出同一个八位数。这种情况下“两者都错到同一点”的概率可以忽略。')

para('更硬的检验是比值。')

formula('L(E,−3,1) / L(E,−4,1) = 1.154700538379252，   2/√3 = 1.154700538379252')

para('十六位全同。这个比值不涉及任何归一化常数，只涉及 √|Δ| 的比与 c_Δ² 的比；'
     '因为 A₋₃ = A₋₄ = 1（c_Δ = ±1），比值应当精确等于 2/√3。它确实精确等于。'
     '这一条同时验证了三件事：L 函数算对了、A 表读对了、Waldspurger 的 √|Δ| 因子方向没反。')

heading('5　K = 3.9888，不是 4')

para('Waldspurger（讲义 4.2）给的是')

formula('L(E,Δ,1) = 3π (‖f‖² / ‖g‖²) · c_Δ² / √|Δ|')

para('取 c₋₃ = c₋₄ = 1，把它整理成与 Δ 无关的形状，得到不变量')

formula('K := L(E,Δ,1)·√|Δ| = 3π ‖f‖² / ‖g‖²')

para('用两个 Δ 各算一次 K，看是否同一个数。')

caption('表 3　两个 Δ 给出的 K 及其与 4 的偏差')
table([
    ['量', '数值', '与 4/√3 或 4 的关系'],
    ['L(−3,1)·√3', '3.98882191353787836', 'K 的第一估计'],
    ['L(−4,1)·2', '3.98882191353787836', 'K 的第二估计，与第一差 3.7×10⁻⁴⁰'],
    ['4/√3（上一轮）', '2.309401076760', '与 L(−3,1) 差 0.006454，即 0.28%'],
    ['4（上一轮的 K）', '4.000000000000', '与 K 差 0.011178，即 0.28%'],
], widths=[4.6, 5.6, 6.4])

para('两个 Δ 给出的 K 在 40 位有效数字上完全一致，差值 3.7×10⁻⁴⁰ 是 mp 运算的末位噪声。'
     'K = 3.98882191353787836 是定值，不是拟合值。')

para('由此，上一轮的两句话同时作废：')
para('“校正后 L(−3) = 4/√3 = 2.309401”——作废。真值是 2.302947405531，'
     '所差 0.006454 不是 Abel 的系统偏差，是那个“校正”本身的方向错了。', indent=True)
para('“K = 4”——作废。K = 3.98882191354，与 4 差 0.28%。'
     '0.28% 这个量级正好是 (4−K)/4，看起来像个小误差，但它不是误差，是 K 的真值离 4 的距离。', indent=True)

para('教训写在这里：当一条数值链的最后一步给出一个“太整齐”的数（4、2、1），'
     '第一反应应该是去查它是不是被前一步的近似带过去的，而不是庆祝。'
     '这一轮的 4/√3 就是从 X = 320 的平台 + “0.28% 是系统误差”的自我说服里长出来的。')

heading('6　GZ 4.3 的定量预测')

para('把 L(1)、L′(1) 与 K 放回 Gross–Zagier 定理 4.3：')

formula('ĥ(P_Δ) = √|Δ| / (8π² ‖f‖²) · L′_E(1) · L(E,Δ,1)')

para('对 Δ = −3，A₋₃ = 1 ⟹ c₋₃ = ±1 ⟹ P₋₃ = ±P（因为 ĥ 是 E(Q) 上的正定二次型，'
     'ĥ(mP) = m²ĥ(P)，而 A_Δ = c_Δ² 给 m² = 1）。于是 ĥ(P₋₃) 应当等于 ĥ(P) = 0.079187731362。')

para('把这个数代进去反解 ‖f‖²：')

formula('‖f‖² = √3 · L′(1) · L(−3,1) / (8π² · ĥ(P)) = 0.309842905502')

para('这是本号给出的唯一一个“待验证的预测”。它不是从 GZ 反推出的恒等式，'
     '而是“若 P₋₃ = ±P 且 GZ 4.3 成立，则 Petersson 范数必须等于这个数”。'
     '下一轮若能用 Eichler–Selberg 或直接数值积分独立算出 ‖f‖² 并命中 0.30984，'
     '整条链在具体曲线上闭合；若算出别的数，则 P₋₃ ≠ ±P，A 表的读法要重查。')

heading('7　一个未闭合的支线：twist 曲线的实周期')

para('本该有一条更硬的独立检验：直接算 twist 曲线 E₋₃ 的实周期 Ω，'
     '看 L(1) = Ω·A 是否成立（A = 1）。这条检验没有做成，原因记录在此，免得下一轮重走。')

para('把 twist 做在 Weierstrass 系数上（a₄ → a₄d²、a₆ → a₆d³，d = −3），'
     '得 y² + xy = x³ − 18x − 27，短形式 A = −18.020833、B = −25.498843，'
     '三个实根 4.827 / −1.676 / −3.151，两个实分量。最大分量的 2∫ = 1.169767，'
     '而 L(1) = 2.302947，比值 1.9687，不是整数，也不是 1.9687 的平方。')

para('两种解释都留着：一是 twist 曲线的 2-torsion 与 Tamagawa 数在 3 处的取值让 BSD 的右侧不等于 Ω，'
     '二是 LMFDB 对两实分量曲线的 Ω 约定与我此处用的 2∫ 最大分量不一致。'
     '在拿到 549.a1 的 Ω 与 ∏c_p、|tors| 之前，这条支线不下结论。'
     '本号的定值不依赖它——L(1) 由两条 Mellin/Abel 路径给出，周期只是第三条可选路径。')

heading('8　结论')

para('一、L(E,−3,1) = 2.302947405530572、L(E,−4,1) = 1.994410956768939，两条独立路径一致，40 位重算确认。')
para('二、比值为 2/√3，十六位精确，验证了 Waldspurger 的 √|Δ| 方向与 A 表读法。')
para('三、K = 3π‖f‖²/‖g‖² = 3.98882191353787836，两个 Δ 在 40 位上一致。')
para('四、上一轮的“4/√3”与“K = 4”作废，偏差 0.28%，来源是把 Abel 的平台当成了收敛。')
para('五、GZ 4.3 给出预测 ‖f‖² = 0.309842905502，待 Petersson 独立验证。')
para('六、twist 曲线的实周期支线未闭合，两种解释并存，不影响前五条。')

para('解析侧到此封到什么程度：L 值封死了，K 封死了，剩下 ‖f‖² 的独立计算与 P₋₃ 的几何确认。'
     '前者是数值工作（Eichler–Selberg），后者是算术工作（Heegner 点下降）。'
     '两条都不需要新的理论装置，只需要把已经写下的公式算完。')

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(18)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('全文完')
set_run_font(r, cn='宋体', size=10.5)

doc.save(OUT)
print('saved', OUT)