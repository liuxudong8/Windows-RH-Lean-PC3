# -*- coding: utf-8 -*-
"""生成 58 号 docx：Λ 路线第二次封口"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\58_Lambda路线第二次封口.docx'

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
r = p.add_run('58 号　Λ 路线第二次封口')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('换算定死为 λ = 4t，两条区间被堵，以及 t_k 曲线为什么测不出来')
set_run_font(r, cn='楷体', size=12)

para('一句话：λ = 4t 定死了，不是 t/4。定死之后，上界方向被 de Bruijn 的单调性堵住，'
     '反例方向被 Ξ 的指数小堵住，中间的可测窗口只有 k ≤ 8，而那里给不出 p。'
     '这条路到此为止：它能证伪，但由于 exp 型精度墙，连证伪的射程也有限。')

heading('1　问题：57 号留下的三件事')

para('57 号结尾记了五条未核，其中三条在这一轮被处理：λ 与 t 的换算方向、"区间是否为空"这个说法是否成立、'
     '以及 t_k 曲线能不能定出衰减指数 p。')

para('顺序不能颠倒。换算方向不定，后面两件事的区间坐标全是错的——λ = 4t 与 λ = t/4 相差 16 倍，'
     '“该扫哪里”完全不同。所以先把换算钉死，再看区间，最后看测量。')

heading('2　换算定死：常数 1/8 的硬核对')

para('不做任何记忆性的推演，直接从积分核对。标准形式的那一边是：')
formula('∫_0^∞ Φ_std(u) cos(zu) du = ?', size=12)

para('用 GL 800（mp 精化节点）、40 位，在 z = 0, 3, 6, 9, 12 五个点上算，'
     '并与 Ξ(z) 和 Ξ(z/2) 分别相比。结果与 Ξ(z/2) 的比值在五个点上是同一个数（表 1）。')

caption('表 1　标准 Φ 的 Fourier 常数核对（40 位，GL 800）', keep=True)
table([
    ('z', '∫Φ_std·cos(zu)du', '与 Ξ(z/2) 之比'),
    ('0', '6.2140097274 × 10⁻²', '0.12500000'),
    ('3', '5.8986617138 × 10⁻²', '0.12500000'),
    ('6', '5.0395650907 × 10⁻²', '0.12500000'),
    ('9', '3.8608192365 × 10⁻²', '0.12500000'),
    ('12', '2.6336547044 × 10⁻²', '0.12500000'),
], widths=[2.0, 7.4, 6.0], aligns=[C, R, R], font=9)

para('所以标准关系是 1/8·Ξ(z/2) = ∫Φ_std·cos，与 arXiv:0808.0640 的写法一致。'
     '注意 Ξ 的自变量被除以 2，这是唯一的缩放点，容易读成 u 的缩放。')

para('我们的 Φ 与标准的关系是逐项恒等的：')
formula('Φ_mine(u) = Σ(2π²n⁴e^(9u/2) − 3πn²e^(5u/2))e^(−πn²e^(2u)) = Φ_std(u/2)', size=11)

para('代入 u = 2v 立即得到 u_mine = 2u_std：mine 的尺度是标准的两倍。再看 H 的定义，'
     '把 e^(tu²) 一并换过去：')
formula('H_t^mine(z) = 4∫e^(tu²)Φ_std(u/2)cos(zu)du = 8·H_(4t)^std(2z)', size=11)

para('全实性在同构下不变：H_t^mine 全实 ⟺ H_(4t)^std 全实 ⟺ 4t ≥ Λ。所以 λ = 4t，'
     '而我们 t 轴上的全实集下端 t_c 与 Λ 的关系是 Λ = 4t_c。')

para('还有一条独立的旁证。标准 H_λ 在 λ = 0 时的零点应当在 2γ_k，因为 ∫Φ_std·cos 的零点满足 z/2 = γ_k。'
     '实测前四个是 28.2695、42.0441、50.0217、60.8498，正好等于 2γ₁、2γ₂、2γ₃、2γ₄。'
     '尺度差 2、符号同向，三种读法互相锁定。')

heading('3　2 倍残差同时归位')

para('56 号 §7 记过一个没有归位的 2 倍残差：实测系数 4 与 arXiv:0808.0640 的 1/8 之间差一个 2。'
     '这一条现在解决了，而且解决方式和换算同源。')

para('把 Φ_mine = Φ_std(u/2) 代进我们的 H_0，用第 2 节的恒等式：')
formula('H_0^mine(z) = 4∫Φ_mine·cos(zu)du = 4·2∫Φ_std·cos(2zv)dv = 8·Ξ(z)/8 = Ξ(z)', size=11)

para('也就是说 4∫Φ_mine·cos(zu)du 恰好等于 Ξ(z)，系数 4 是精确的，不是 0.5 倍。'
     '60f 那次逐点核对报的“每处正好 0.5 倍”，是因为该脚本的 H 定义里多乘了一个 1/2。'
     '整条链上唯一的 2 就在这儿：它不是残差，是 H 定义多写的那个因子。')

para('这条的意义不只是消掉一个疑点。它说明第 2 节的换算不是靠记忆或文献，而是靠两个独立的算术事实锁死的：'
     '常数是 1/8（表 1，五个点同值），零点在 2γ_k（实测四个值）。两者只有 λ = 4t 能同时满足。')

heading('4　符号：用数值否证定死，不靠文献')

para('换算还有一个自由度：λ = ±4t。文献里两种约定都出现过——Wikipedia 用 e^(+λu²)，'
     'arXiv:2211.17269 用 e^(−ℵx²)。符号反了，区间整体镜像，后果和方向错一样严重。')

para('这一条不用查原文，用我们自己的数据就能否证。前提只有两个已知定理事实：Λ ≥ 0（Rodgers–Tao）'
     '和 Λ ≤ 0.22（Polymath15）。')

para('若 λ = −4t，则 t ∈ (0, 3] 对应 λ ∈ [−12, 0)。这一段整个落在这 λ < 0 < Λ 的区域里，'
     '按定义必有复零点。而实测是 20 个零点、6 个 t、1.2 × 10² 次追踪，最大 |Im| 严格为 0。'
     '直接矛盾，否证。', indent=True)

para('若 λ = +4t，则 t ∈ (0, 3] 对应 λ ∈ (0, 12]，全部大于 Λ ≤ 0.22，必全实。与观测一致。', indent=True)

para('所以 λ = +4t。这个论证只用了一条定理和一个实测，没有引用任何关于 e^(±λu²) 约定的记忆。')

heading('5　“区间为空”这句说过头了')

para('上一轮我说 t ∈ (0, 0.055] 这个区间是空的，理由是 t = 0 全实 ⇒ Λ ≤ 0 ⇒ 所有 t > 0 全实。'
     '这句话有一半是错的，需要分开说。')

para('错的那一半：t = 0 全实 ⟺ RH，这是定义，不是已知命题。我只在数值上验到 γ = 811，'
     '不能拿它当“t = 0 严格全实”用。去掉这个前提，t ∈ (0, 0.055] 并不空——'
     '若 RH 假且 Λ ∈ (0, 0.22]，则 t_c ∈ (0, 0.055]，反例必然出现在这段里。所以它是“反例必在处”，不是空集。')

para('对的那一半：只要 t = 0 全实这个前提成立（哪怕是数值意义上到 811），上界方向就堵死了。'
     '因为 de Bruijn 的全实集是 [Λ, ∞)，t = 0 全实给 Λ ≤ 0，于是任何 t > 0 都全实。'
     '想在 t ∈ (0, 0.055] 里找到复零点来改善上界，等于要求这个区间不全实，而那正是 RH 的否定。')

para('还有一个定量上的说法，比逻辑更直观：t = 0.055 对应 λ = 0.22，此时 γ₁ 从 14.134725 只挪到 14.071，'
     '动了 0.45%。这个区间在数值上和 t = 0 不可分。所以就算不堵逻辑，这里也测不出东西。')

heading('6　t_k 曲线：设计是对的，但工具到不了')

para('上一轮提出的测量方案本身没有问题，这里先把它的结构写清楚，因为后面要判断它为什么失效。')

para('对每个 k，定义 t_k 为第 k 个零点离开实轴的阈值。de Bruijn 的全实集是 [Λ, ∞)，'
     '换成 t 坐标是 [t_c, ∞)，t_c = Λ/4。于是 t_k 随 k 单调递增，t_c = sup_k t_k = lim t_k，'
     '每个 t_k 给出一个严格上界 Λ ≤ 4t_k。')

para('这确实不是经验归纳：单调性来自定理，极限存在，每加一个 k 都在改进同一个量的上界。'
     '所以设计是对的。问题出在“算第 k 个零点”这一步。')

heading('7　精度墙：每单位 z 要 0.34 位有效数字')

para('要判断第 k 个零点是否在实轴上，必须把 H_t 在 z ≈ γ_k 处算准。而 Ξ 在实轴上的量级是指数小的：')
formula('Ξ(z) ~ e^(−πz/4)', size=12)

para('要在 z 处把 H_t 算到相对精度 1，需要约 πz/(4 ln10) ≈ 0.34z 位有效数字。'
     '同时，求积节点数还要按 z/2 增长（每半个周期至少一个节点）。两条加起来，成本随 z 指数增长。')

para('这解释了为什么 20/50/100 跑不出来。表 2 把账单列出来，其中最后一列是用 10⁻²⁵ 的残差底'
     '（自己写的 Legendre 递推精化之后的最好水平）去比信号的结果。')

caption('表 2　H_t 在 γ_k 处的可算性', keep=True)
table([
    ('k', 'γ_k', 'Ξ 量级', '所需位数', '残差/信号'),
    ('1', '14.1', '10⁻⁵', '5', '10⁻²⁰'),
    ('5', '32.9', '10⁻¹¹', '11', '10⁻¹⁴'),
    ('8', '43.3', '10⁻¹⁵', '15', '10⁻¹⁰'),
    ('10', '49.8', '10⁻¹⁷', '17', '10⁻⁸'),
    ('50', '143.1', '10⁻⁴⁹', '49', '10²⁴'),
    ('100', '236.5', '10⁻⁸¹', '81', '10⁵⁶'),
], widths=[1.6, 3.0, 3.4, 3.4, 4.0], aligns=[C, R, R, R, R], font=9)

para('k = 20 就要 27 位有效数字的 Ξ，k = 50 要 49 位，k = 100 要 81 位，而且节点数同步上涨。'
     '这不是“再跑久一点”的问题：位数需求是 z 的线性函数，成本是指数函数。')

para('诊断过程本身也值得记一笔。第一版用 numpy 的 Legendre 节点，在 z ≈ 21 处得到 5 × 10⁻¹⁴ 的常数偏置，'
     '而且加节点完全不收敛（400 → 2.8 × 10⁻¹⁴，800 → 8.7 × 10⁻¹⁵，1200 → 5.7 × 10⁻¹⁴，2400 → 6.7 × 10⁻¹⁴）。'
     '换成自写的 Legendre 三项递推加 mp 精化之后，偏置降到 1.6 × 10⁻²⁵，并且 4∫Φ = Ξ(0) 在 20 位上精确吻合：')

formula('4∫Φ_mine(u)du = 0.49712077818831410991 = Ξ(0)', size=11)

para('所以公式没错，是节点精度在 z 大时放大了相位误差。这堵墙不是算错，是算准的代价。')

heading('8　可测区 k ≤ 8 的结果：给不出 p')

para('在 k ≤ 8 的可测窗口里，沿 t 向负追踪（步长 0.01，范围到 −1.0），结果如表 3。')

caption('表 3　k ≤ 10 的复化阈值追踪', keep=True)
table([
    ('k', 'γ_k', 'd_k', 't 范围', '结果'),
    ('1', '14.135', '6.89', '[−1, 0]', '未临界，全实'),
    ('2', '21.022', '3.99', '[−1, 0]', '未临界，全实'),
    ('3', '25.011', '5.41', '[−1, 0]', '未临界，全实'),
    ('4', '30.425', '2.51', '[−1, 0]', '−0.99，跳根'),
    ('5', '32.935', '4.65', '[−1, 0]', '−0.99，跳根'),
    ('6', '37.586', '3.33', '[−1, 0]', '未临界，全实'),
    ('8', '43.327', '4.68', '[−1, 0]', '未临界，全实'),
    ('10', '49.774', '3.20', '[−1, 0]', '−0.47，跳根'),
], widths=[1.6, 3.0, 2.6, 3.6, 4.8], aligns=[C, R, R, C, L], font=9)

para('三处“临界”都不是复化。判据很简单：若 t_k 真的存在，它应当随 k 单调递增，并且与相邻零点间距 d_k '
     '有稳定的关系（de Bruijn 的图像是相邻零点靠拢、碰撞、离开实轴，阈值由 d_k 控制）。'
     '而实测的三个值 −0.99、−0.99、−0.47 既不单调，t_k/d_k² 也是散乱的 −0.157、−0.046、−0.046。'
     '它们是 t 很负时零点右移、间距压缩导致的 Newton 跳根，不是物理阈值。')

para('结论：p 定不出来。不是“还没算到”，是这个工具在 k ≥ 20 上测不到，而在 k ≤ 8 上信号全是“未临界”，'
     '没有可拟合的点。要得到 p，必须先把 H_t 在 z ≫ 50 处算准，那需要 50 位以上加指数增长的节点。')

heading('9　我上一轮那个“1/k”是错的')

para('上一轮我说这条路的灵敏度是 1/k 型，“k 每增 10 倍上界改善 p 个量级”。这一句要撤回。')

para('真正的瓶颈是 H_t 自身的分辨率，它与 z 的关系是指数的（表 2），不是 1/k。'
     '“追到第 k 个零点”听起来只多走一步，但每一步要多付 14% 的位数（e^(π/4) ≈ 2.19 每单位 z，'
     '换成十进制每单位 z 约 0.34 位）和成比例的节点。所以是 exp 墙，比 1/k 狠得多。')

para('这个修正还有一个连带后果，要落到 57 号头上：61 号用 GL 800、40 位，在 z ≈ 21 处的残差约 10⁻¹⁴，'
     '而 Ξ(γ₈) ~ 10⁻¹⁵。所以 57 号 §2 的“12 个零点虚部全零”必须降级：'
     'k = 1 到 3 可信（Ξ ~ 10⁻⁵ 以上），k = 4 到 5 勉强，k ≥ 6 是噪声。'
     '同一份文档里 γ₄、γ₈ 的压缩比（0.847、0.916）不可用，只有 γ₁（0.766）站得住。')

para('57 号的其余结论不受影响：证据二（围道被 γ₁ 追上）只用 γ₁，证据三（参照 Hankel）用的是已知零点，'
     '都不依赖 k ≥ 4 的追踪。受影响的只有“虚部全零”这条证据的覆盖面。')

heading('10　判词与未核')

para('九句。')

para('一，λ = 4t，不是 t/4。三条独立证据：常数 1/8 在五个点上精确（表 1）、Φ_mine = Φ_std(u/2) 的代数恒等、'
     '标准 H_λ 的零点在 2γ_k。', indent=True)

para('二，2 倍残差归位：4∫Φ_mine·cos = Ξ(z)，系数 4 精确。60f 的“0.5 倍”是 H 定义多乘了 1/2，'
     '整条链上唯一的 2 就在这儿。', indent=True)

para('三，符号 λ = +4t 由数值否证定死：λ = −4t 会把 t ∈ (0, 3] 送进 λ < 0 < Λ 的区域，'
     '那里必复，而实测 20 个零点全实。', indent=True)

para('四，t ∈ (0, 0.055] 不是空区间，是“若 RH 假则反例必在处”。但上界方向被单调性堵死：'
     't = 0 全实（哪怕数值意义上）就蕴含所有 t > 0 全实。', indent=True)

para('五，t_k 曲线的设计是对的（单调、极限存在、每个 t_k 是一个严格上界），但工具到不了：'
     'k = 20 需要 27 位，k = 100 需要 81 位，节点数同步指数增长。', indent=True)

para('六，成本是 exp(πz/4) 型，不是 1/k 型。上一轮那个“1/k 灵敏度”撤回。', indent=True)

para('七，可测区 k ≤ 8 给不出 p：六个数是“未临界”，三个“临界”是与 d_k 无关的跳根伪影。', indent=True)

para('八，57 号 §2 的“12 个零点虚部全零”降级为 k ≤ 3 可信、k ≤ 5 勉强、k ≥ 6 是噪声。'
     'γ₄、γ₈ 的压缩比不可用。', indent=True)

para('九，这条路定性为可证伪不可证实，而且连证伪的射程也有限：'
     '要排除 Λ > ε，需要把 k 推到 ε 决定的尺度，而那个尺度上 H_t 已不可算。', indent=True)

para('未核五条。')

para('一，0.34 位每单位 z 是抓主项 Ξ ~ e^(−πz/4) 得到的估计。多项式前因子没有算进去，'
     '实际所需位数可能略高或略低。', indent=True)

para('二，用解析展开 H_t = e^(−t∂_z²)Ξ 绕开相消没有试。它只在 |t| 小时收敛，'
     '而我们测到 |t| = 1 还未复化，所以前景不乐观，但没有证伪。', indent=True)

para('三，t < −1 的追踪没做。t = −1 时 γ₁ 已右移 1.2（14.13 → 15.31），间距压缩，跳根风险大。'
     '若 t_k 真的落在 −1 以下，本轮等于没测到。', indent=True)

para('四，57 号 §10 的五条里，本文只动了第三条（换算），另四条原样有效。', indent=True)

para('五，52 号的矩方法与本文的零点方法在 Λ 上没有交叉核对。两者若能给出同一个 t_c，'
     '才是这套工具链第一次自我一致；目前只有零点方法一侧的数据。', indent=True)

para('支撑材料：_probe_64_neg.py（t < 0 追 20 个零点，_probe_64_neg.json）、'
     '_probe_65_scale.py（常数 1/8 五点核对与标准 H_λ 负 λ 零点，_probe_65_const.json、_probe_65_std.json）、'
     '_probe_66_far.py（20 个零点 × 6 个 t，_probe_66_far.json）、'
     '_probe_69_tk3.py 与 _probe_70_diag.py（节点精度诊断）、'
     '_probe_71_tk4.py（k ≤ 10 的复化阈值，_probe_71_tk4.json）。')

doc.save(OUT)
print('saved', OUT)