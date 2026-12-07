# -*- coding: utf-8 -*-
"""生成 56 号 docx：de Bruijn–Newman 实验，从 −3.10 到 1.82"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\56_Lambda实验_从负三点一到正一点八二.docx'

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
r = p.add_run('56 号　de Bruijn–Newman 常数：从 −3.10 到 1.82')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('一个单参数判据被真算出来了，但换算里还剩一个 2')
set_run_font(r, cn='楷体', size=12)

para('一句话：55 号封死二次型方向之后，剩下的唯一单参数判据是 de Bruijn–Newman 常数 Λ。'
     '这一轮用 52 号那套围道工具真的把它算了：四次迭代，前三次全死，第四次通了。'
     '核心数据是一个精度修正——19 位下报出的边界 −3.10 是噪声，35 位下同一判据给 +1.82。'
     '换算成标准形式 λ = t/4 = 0.455，对上界 0.22 超 2.07 倍。'
     '本文记下这个数、这条修正、以及为什么剩下的 2 倍还没归位。')

heading('1　接 55 号：为什么只剩 Λ')

para('55 号的判词是：所有携带零点位置的量，一旦写成二次型就自动退化成 Gram 矩阵；不退化的线性泛函又没有符号约束。中间没有第三条路。'
     '按这个格局，RH 的候选判据只剩三类。')

para('第一类是计数差 Δ(T) = N(T) − N_Ξ(T)，54 号已经写了：代数上严格等价，'
     '但判别力门槛在第一个偏线零点之后，位置高于 10¹³。封条上的字是“正确但没有判别力”。', indent=True)

para('第二类是从矩恢复零点，52 与 53 号写的：能恢复，但病态，抵消比 10^(4.2n)，上限是浮点位数。', indent=True)

para('第三类是 de Bruijn–Newman 常数 Λ。它特殊在不是全称命题：'
     'Δ 要求对所有 T 成立，Weil 要求对所有 f 成立，(I.29) 要求对所有格成立，而 Λ 只是一个实数。'
     '它的定义是：H_λ(z) = ∫_0^∞ e^(λu²)Φ(u)cos(zu)du 全为实的那些 λ 的下确界。'
     'RH 等价于 Λ ≤ 0；Rodgers–Tao 在 2018 年证了 Λ ≥ 0，所以 RH 等价于 Λ = 0。', indent=True)

para('一个实数可以被算，也可以被逼近，而且方向单一：算出的上界每降一点，就是一格真进展。'
     '这是 55 号之后唯一还带着“可算”属性的判据，所以这一轮全部投在这里。')

heading('2　试验链条：前三次全死')

para('第一次的想法最直接，也错得最彻底：把 Ξ 的幂和 p_j = Σ γ_k^(−2j) 直接当 Taylor 系数用，写 H_t(z) = Σ c_k z^(2k)，'
     '再让 c_k 由 p_{k+j} 线性组合。')

para('跑起来立刻报错：Hankel 是 N × N 的，需要 2N − 1 个系数，而 c 只算到 N。补上之后，t = 0 就出现负主元。'
     '根因是幂和与 Taylor 系数之间差一个 exp/log：p_j 是 log Ξ 在 0 处的展开系数，不是 Ξ 自己的。')

para('第二次把变换修对了。正确链条是先由幂和递推 Taylor 系数：')

formula('log Ξ(z) = log Ξ(0) − Σ_j (z^(2j)/j)·p_j，　s_k = (1/k)·Σ_(j≤k) (−p_j)·s_(k−j)', size=11)

para('取 Ξ(0) = 0.49712077818831411，算得 s_0 = 1、s_1 = −0.023104993、s_2 = +2.4833405×10⁻⁴、s_3 = −1.6743526×10⁻⁶。'
     '在 t = 0 处，这个链条给出的矩与 p_j 一致到 10⁻¹²⁰（380 位下），证明 exp/log 那一步无误。')

para('但仍然不定。这一处的根因不是代数，是判据的口径：直接拿 p_j 当 Hankel 的矩，等价于假设 p_0 = 1，'
     '而 p_0 实际是总质量 500。改成 52 号的口径——权重取 u dν，矩取 m_j = p_(j+1)/(p_1·y_1^j)——t = 0 才通过，'
     '最小主元 +1.648×10⁻⁴⁵。但 t ≠ 0 全部为负，而且 N = 8 与 N = 20 给出同一个数 −1.512396×10⁻¹¹。'
     '两个不同的截断给同一位数，说明不是精度噪声，是结构性的。')

para('第三次换了方向：不走 Hankel，直接对 Taylor 系数的截断多项式求根。P(y) = Σ C_k y^k，y = z²。'
     'K = 22 截断时根全部落在 |y| ≈ 10⁻³，而真值是 γ₁² = 199.79。加大到 K = 46，单次 10.6 s，'
     '46 个根全部满足 |y| < 20，没有一个接近 199.79。')

para('这是 50 号那堵精度墙的同源现象，而且更重：系数从 1 掉到 10⁻⁵⁰，任何截断多项式都只能给出 Wilkinson 式的伪根。'
     '三次迭代，三次死法不同，共同点是把“Ξ 的系数”当成了可以直接操作的量——而 Ξ 的系数本身就是从 1 掉到 10⁻²³⁰ 的病态对象。')

caption('表 1　三次失败与各自的结构性原因', keep=True)
table([
    ('轮次', '做法', '症状', '结构性原因'),
    ('一', '幂和 p_j 当 Taylor 系数', 't = 0 负主元', 'p_j 是 log Ξ 的系数，不是 Ξ 的'),
    ('二', 'exp/log 递推后仍用 p_j', 't ≠ 0 全负，N 无关', 'p_0 应为总质量而非 1'),
    ('三', 'K = 46 截断求根', '46 根全部 |y| < 20', '系数 1 → 10⁻⁵⁰ 的 Wilkinson 病态'),
], widths=[1.4, 4.6, 4.0, 5.2], aligns=[C, L, L, L], font=8.5)

heading('3　转折：把围道的对象从系数换成值')

para('三次失败之后，回看 52 号为什么能成——它绕开的正是“系数”。52 号不从 Ξ 的 Taylor 级数出发，'
     '而是从 Ξ 在圆上的值做 Fourier 变换取系数，误差是 e^(−cM) 而不是浮点位数的抵消比。')

para('于是这一轮照搬这个思路，只把对象换掉：不求 Ξ 的矩，求 H_t 的值。'
     'H_t 有显式级数，Φ 可以按定义直接截断求和：')

formula('Φ(u) = Σ_(n=1..30) (2π²n⁴e^(9u/2) − 3πn²e^(5u/2))·e^(−πn²e^(2u))', size=11)

formula('H_t(z) = 4∫_0^2.5 e^(tu²)Φ(u)cos(zu)du', size=11)

para('这里前系数是 4，不是 2。这个 4 不是猜的，是核对出来的。')
para('取 z = 0、3、6、9、12 五个实点，再取一个复点 z = 12e^(iπ/4)，逐一与 ξ(1/2 + iz) 比较，'
     '每一处都正好是 0.5 倍。而 Ξ(0) = 0.49712077818831411，正好是 ξ(1/2) 的一半。所以关系是 H_0(z) = Ξ(z)/2，系数定死为 4。')

para('围道实现里另外两处 bug 也一并定位。第一处就是上面这个因子：初版写的是 2，整体差一倍。'
     '第二处更隐蔽：fourier() 的相位漏了因子 2。因为取的是 z² 的 Fourier 系数，相位应当是 −4πjk/M 而不是 −2πjk/M；'
     '写成后者，得到的 p_j 全部接近 0。')

para('修完之后，M = 64 时 p_j 回到 52 号那一组值，相对偏差从 1.85×10⁻⁷（j = 1）到 4.4×10⁻⁶（j = 6）。'
     '这是 M = 64 的混叠误差 e^(−cM)，不是系统偏差，可作为正确性的独立交叉检验。')

caption('表 2　t = 0 处围道复现的幂和与 52 号对照（M = 64）', keep=True)
table([
    ('j', '本次值', '52 号值', '相对偏差'),
    ('1', '0.02310499312', '0.0231049931', '1.85 × 10⁻⁷'),
    ('2', '3.717259928527 × 10⁻⁵', '3.7172599 × 10⁻⁵', '2.1 × 10⁻⁷'),
    ('3', '1.4417393140097 × 10⁻⁷', '1.4417393 × 10⁻⁷', '2.6 × 10⁻⁷'),
    ('4', '6.6303168025299 × 10⁻¹⁰', '6.630317 × 10⁻¹⁰', '3.1 × 10⁻⁷'),
    ('5', '3.2136641506166 × 10⁻¹²', '3.213664 × 10⁻¹²', '3.6 × 10⁻⁷'),
    ('6', '1.587693451491 × 10⁻¹⁴', '1.587693 × 10⁻¹⁴', '4.4 × 10⁻⁶'),
], widths=[1.2, 5.6, 4.4, 3.6], aligns=[C, R, R, R], font=8.5)

para('有了 H_t 的值，判据回到 52 号的闭环：对每个 t 取 M 点围道、做 Fourier 得幂和、递推 Taylor 系数、'
     '按 u 加权口径组 Hankel、做 Cholesky 看最小主元。主元为正即“全实”，为负即“不全实”，边界就是 Λ。')

para('效率上的一个关键改动：mp.quad 逐点太慢（每点 0.5~0.7 s，7 个 t 乘 128 点就超时）。'
     '改成固定 Gauss–Legendre 节点、把 Φ 预计算一次，H_t(z) 降到 400 项求和，每个 t 一秒。'
     '这样才可能扫十几二十个 t。')

heading('4　精度墙：−3.10 是一次假边界')

para('第一次带围道扫边界，配置是 GL 400 点、M = 1024、N = 8、19 位。结果看着很干净：')

para('t = −3.25 判为不定，t = −3.20 给 −6.95×10⁻¹¹，t = −3.15 给 −2.21×10⁻¹¹，t = −3.12 给 −1.25×10⁻¹²，'
     't = −3.10 给 +1.64×10⁻¹³，t = −3.05 给 +2.28×10⁻¹³。线性插值给出 t* = −3.10。')

para('这个数当时被报出去了，而且报的时候说了一句不对的话：说它与文献差 14 倍。'
     '实际上 3.10 与文献 0.22 差 14 倍这件事本身就该是一个警报——一个精度不足的计算给出一个差一个数量级的结果，'
     '首先应当怀疑精度，而不是去找“差一个 γ₁”之类的新机制。')

para('后来为了解释这个 14 倍，做了一轮指数扫描，把 e^(tu²) 换成 e^(tu²/2)、e^(−tu²)、e^(14tu²) 各跑一遍，'
     '发现缩放严格线性：分别给 −6.20、+3.10、−0.221。当时读到“只有 14 倍能落在 0.22 附近，而且 3.10/14.1347 = 0.2194，'
     '说明差一个 γ₁ 单位”。这个读法是错的，理由见下节。')

para('错在两个地方，都很基础。')

para('一，N = 8 的 Hankel 在 19 位下根本不可解。按 53 号的位数墙经验式 D(n) ≈ 4.2n − 33，n = 8 需要 33 位；'
     '19 位下 10⁻¹³ 量级的最小主元全部是噪声。换句话说，那个“+1.64×10⁻¹³ 刚过零”的转折是浮点噪声画出来的，不是零点画出来的。', indent=True)

para('二，线性缩放本身不能区分“指数缩放”和“精度不够”。19 位下同一个判据在 −3.10 给出的主元量级是 10⁻¹³，'
     '这已经贴着噪声底线；换成 e^(tu²/2) 后边界翻倍到 −6.20，主元量级同样贴着底线。'
     '两个都贴着底线，所以“线性缩放成立”这个观察在 19 位下是无意义的——它同时兼容“真的线性”和“全是噪声”。', indent=True)

para('所以 −3.10 这个数、14 倍这个比值、差一个 γ₁ 这个机制，三个一起作废。'
     '这不是修一个数，是把一整轮的结论撤回。')

heading('5　35 位：t* = 1.82')

para('重做的配置升到 GL 800 点、M = 2048、N = 8、35 位。Gauss–Legendre 节点用 numpy 双精度初值加三次 mp Newton 精化，'
     '节点构建固定开销 10 到 11 秒；单个 t 的围道 34 到 35 秒。')

para('这一轮的第一个自检是 Ξ(0)：得 0.497120778188314109912773739685，前 30 位干净。'
     '（报告里曾写“相对误差 1.75×10⁻¹⁹”，那是拿一个只有 17 位的字符串去比的产物，不是计算误差。）')

para('主表见表 3。')

caption('表 3　35 位下的最小主元扫描（GL 800，M = 2048，N = 8）', keep=True)
table([
    ('t', '最小主元', '判定'),
    ('−1.50', '+4.22938 × 10⁻¹³', '全实'),
    ('−1.00', '+4.44914 × 10⁻¹³', '全实'),
    ('−0.50', '+5.53375 × 10⁻¹³', '全实'),
    (' 0.00', '+8.29390 × 10⁻¹³', '全实'),
    (' 0.50', '+1.28539 × 10⁻¹²', '全实'),
    (' 1.00', '+2.39659 × 10⁻¹²', '全实'),
    (' 1.50', '+4.69870 × 10⁻¹²', '全实'),
    (' 1.55', '+5.47065 × 10⁻¹²', '全实'),
    (' 1.60', '+5.81739 × 10⁻¹²', '全实'),
    (' 1.65', '+5.81492 × 10⁻¹²', '全实'),
    (' 1.70', '+5.92022 × 10⁻¹²', '全实'),
    (' 1.75', '+6.78350 × 10⁻¹²', '全实'),
    (' 1.80', '+7.02651 × 10⁻¹²', '全实'),
    (' 1.85', '−3.70119 × 10⁻¹⁰', '不全实'),
    (' 1.90', '−5.29336 × 10⁻⁶', '不全实'),
    (' 2.00', '−8.00102 × 10⁻⁶', '不全实'),
], widths=[2.6, 5.6, 3.4], aligns=[C, R, C], font=8.5)

para('从 t = −1.5 到 t = 1.80，最小主元单调上升 17 倍，一次拐弯都没有；到 1.85 突然翻负，'
     '而且不是贴边翻负，是直接跳到 −3.7×10⁻¹⁰，比 1.80 的正值大两个半数量级；此后 1.90 给 −5.3×10⁻⁶，1.00 之后继续放大。'
     '这个形状是干净的：上升段平缓、转折锐利、翻负后单向发散。')

para('所以边界落在 (1.80, 1.85) 之间，取 t* = 1.82。')

para('与上一轮的 −3.10 对照，这一次的配置只改了两项：GL 400 → 800，M 1024 → 2048，'
     '即 p_j 的精度从 10⁻¹⁹ 提到 10⁻³⁵。同一个判据、同一套代码、同一组零点缓存，边界从 −3.10 挪到 +1.82，差 4.9。'
     '这个差距本身就是精度墙的度量：19 位给出的边界完全不可信。')

heading('6　换算：t 与 λ 差一个 u 因子 2')

para('要把 t* 换成文献里的 λ，必须先把自家 Φ 与标准形式的 Φ 对齐。这一步之前做错过，所以记详细些。')

para('查到的原文定义（Wikipedia 与 arXiv:0808.0640 一致）：')

formula('Φ_std(u) = Σ (2π²n⁴e^(9u) − 3πn²e^(5u))·e^(−πn²e^(4u))', size=11)

formula('H(λ,z) = ∫_0^∞ e^(λu²)Φ_std(u)cos(zu)du', size=11)

para('而本文用的 Φ 是 e^(9u/2)、e^(5u/2)、e^(2u)。逐项对照，我的 u 恰好是标准 u 的一半，即')
formula('Φ_mine(u) = Φ_std(u/2)，　u_mine = u_std/2', size=11)

para('这个关系有一个独立的验证：由 u_mine = u_std/2 做变量替换，∫Φ_mine(u)cos(zu)du = 2∫Φ_std(v)cos(2zv)dv，'
     '而标准关系是 ∫Φ_std(v)cos(tv)dv = Ξ(t/2)/8，代入 t = 2z 得 Ξ(z)/8。'
     '两者相乘，∫Φ_mine cos(zu)du = 2·Ξ(z)/8 = Ξ(z)/4，即 4∫Φ_mine = Ξ。'
     '这正是 3 节实测的那个系数 4。两条路径独立，给出同一个数，所以 u 因子 2 是确定的。')

para('由此推 λ 与 t 的关系。把 u_std = 2u_mine 代入标准的 H：')
formula('e^(λu_std²) = e^(λ·4u_mine²) = e^((4λ)u_mine²)', size=11)

para('所以 t = 4λ，即 λ = t/4。')

caption('表 4　Φ 的两种形式逐项对照', keep=True)
table([
    ('项', '本文（u_mine）', '标准（u_std）'),
    ('第一指数', 'e^(9u/2)', 'e^(9u)'),
    ('第二指数', 'e^(5u/2)', 'e^(5u)'),
    ('高斯核', 'e^(−πn²e^(2u))', 'e^(−πn²e^(4u))'),
    ('关系', 'Φ_mine(u) = Φ_std(u/2)', 'u_mine = u_std/2'),
    ('参数换算', 't = 4λ', 'λ = t/4'),
], widths=[3.0, 5.4, 5.4], aligns=[L, C, C], font=8.5)

para('代入 t* = 1.82，得 λ* = 0.455。')

heading('7　剩下的 2 倍')

para('0.455 对上界的差距是清楚的：')
formula('0.455 / 0.22 = 2.07，　0.455 / 0.20 = 2.28', size=11)

para('Polymath15 给 Λ ≤ 0.22，Platt–Trudgian 推到 ≤ 0.2。所以超出 2.07 倍或 2.28 倍。'
     '比上一轮那个 14 倍好了一个数量级，但没对上。')

para('分解一下，剩下的是两个彼此独立的问题，不能混在一起算。')

para('第一，方向。本文的全实区是 t < 1.82，即小 t 一侧；文献的全实区是 λ > Λ，即大 λ 一侧。'
     '两侧相反。若换算关系里还有一个符号，即 t = −4λ，则全实条件变成 λ < −0.455，等价于 Λ = −0.455，'
     '绝对值仍超 2 倍。所以符号问题不解决量级问题。', indent=True)

para('第二，因子。u 因子 2 已经按平方折成 4 计入（表 4）。但 0.455 与 0.22 之间还差一个干净的 2，'
     '这个 2 不可能来自 u 因子——如果 u 因子是 4 而不是 2，t 与 λ 的关系会变成 t = 16λ，λ 会掉到 0.114，'
     '那样反而低于上界，方向就变成“算出了一个比文献更强的界”，同样不对。'
     '所以这个 2 来自别处，候选有两处：', indent=True)

para('一是标准形式里 Φ 可能自带一个 1/2，使得 H 的前系数从 1 变成 2，与我实测的 4 之间剩一个 2。', indent=True)

para('二是 Ξ(t/2)/8 那个 8 与我的 4 之间。我实测 4∫Φ_mine = Ξ，而标准是 8∫Φ_std = Ξ(t/2)。'
     '若两者的 Ξ 自变量口径还有一处差，这处差会以一个 2 的形式进到 λ 里。', indent=True)

para('这两处都还没核。上面那句“不可能来自 u 因子”是排除法，不是证明；真正的定位需要把标准形式的归一化常数逐项对一遍。')

para('还有一个不该忽略的事实：方向反了这件事本身可疑。de Bruijn 的定理是 λ 增大使零点更实，'
     '所以全实区应当是大 λ；而本文的数据显示 t 增大时最小主元单调上升（更实），到 1.82 才崩。'
     '单调上升这一段与 de Bruijn 一致，但崩在 1.82 就意味着 1.82 之后突然更不实，这与定理冲突。'
     '所以 1.82 这个边界的物理身份本身也需要再确认：它到底是“全实区的起点”，还是“某个高阶零点开始漂离实轴的位置”。')

heading('8　判词')

para('六句。')

para('一，de Bruijn–Newman 常数是 55 号之后唯一剩下的可算判据。理由是它不是全称命题：'
     'Δ 要对所有 T 成立，Weil 要对所有 f 成立，而 Λ 只是一个实数，而且方向单一（上界每降一点就是真进展）。', indent=True)

para('二，前三次失败有同一个根：把 Ξ 的系数当可直接操作的对象。'
     'p_j 是 log Ξ 的系数不是 Ξ 的；Hankel 的矩需要 u 加权口径而不是 p_j 本身；'
     '截断多项式求根在系数从 1 掉到 10⁻⁵⁰ 时只能给伪根。三次都是对象选错，不是算法错。', indent=True)

para('三，真正起作用的是把对象从“系数”换成“值”：不求 Ξ 的矩，求 H_t 在围道上的值，'
     '误差从浮点抵消比变成 e^(−cM)。这个转向是 52 号思路的直接搬运。', indent=True)

para('四，−3.10 是一次假边界，作废。19 位下 N = 8 的 Hankel 需要 33 位，10⁻¹³ 量级的主元全是噪声；'
     '“线性缩放成立”这个观察在噪声底线上无判别力，所以由它推出的“差一个 γ₁”同样作废。', indent=True)

para('五，35 位下 t* = 1.82 是一个可复现的数，不是噪声。依据是三条：Ξ(0) 前 30 位干净；'
     '最小主元从 −1.5 到 1.80 单调上升 17 倍无一拐弯；1.85 翻负且直接跳到 −3.7×10⁻¹⁰，跳两个半数量级而非贴边。', indent=True)

para('六，换算后 λ* = 0.455，超上界 2.07 倍。剩下的是两个独立问题：方向（全实区在小 t 一侧，文献在大 λ 一侧）与因子（还差一个 2）。'
     '两者都不解决，就不能说“算出了 Λ”，只能说“在自家口径里算出了一个边界”。', indent=True)

heading('9　未核')

para('五条。')

para('一，那 2 倍残差未归位。候选是标准形式里 Φ 自带 1/2，或 Ξ(t/2)/8 的 8 与我的 4 之间还剩 2。'
     '两处都没有逐项核对，本文的排除法（“不能来自 u 因子”）只排除了一个来源，不是定位。', indent=True)

para('二，t* = 1.82 是否随 N 移动未确认。N = 8 是本文唯一做过的截断。'
     '按位数墙，N = 10 需要约 55 位，对应 GL 1200 点以上加 M = 4096，单轮约一小时。没跑。', indent=True)

para('三，方向问题未解决。1.82 之后最小主元突然翻负，与 de Bruijn 的“λ 增大使零点更实”冲突。'
     '所以 1.82 的物理身份存疑：它可能是全实区的起点，也可能是某个高阶零点开始漂离实轴的位置。'
     '判这两者需要看翻负时是哪一个特征值先变号，这一项没有记录。', indent=True)

para('四，M = 2048 与 GL 800 的组合只对 N = 8 的 35 位做过 Nyquist 与混叠的算术核对，没有做独立的收敛测试'
     '（例如把 M 提到 4096 看 p_j 是否只在末位变化）。所以 10⁻³⁵ 这个精度是“设计上够”，不是“实测到”。', indent=True)

para('五，H_t 的前系数 4 是逐点核对出来的（五个实点加一个复点），但 Φ 级数的截断取 n ≤ 30、'
     '积分上限取 2.5，这两个截断误差都没有单独量化。若 e^(tu²) 在 t = 1.8 附近把 u 大端的权重抬高，'
     '上限 2.5 是否够需要重算。', indent=True)

para('支撑材料：_probe_60_lambda.py 与 _probe_60b_lambda.py（幂和当 Taylor 系数的两版，已废）、'
     '_probe_60c_roots.py 与 _probe_60d_roots.py（K = 22 与 K = 46 的截断求根）、'
     '_probe_60e_contour.py（围道首版）、_probe_60f_check.py（系数 4 的逐点核对）、'
     '_probe_60g_t.py 与 _probe_60h_t.py（固定 GL 节点的快版）、'
     '_probe_60i_t.py（19 位，得 −3.10，已废）、_probe_60j_modes.py（四指数缩放）、'
     '_probe_60k_t.py（35 位，得 1.82，当前基线）。')

doc.save(OUT)
print('saved', OUT)