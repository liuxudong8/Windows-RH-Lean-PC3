# -*- coding: utf-8 -*-
"""生成 54 号 docx：Delta(T) 判据与判别力门槛"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\54_Delta判据与判别力门槛.docx'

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


def table(rows, widths=None, header=True, aligns=None, font=9.5):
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
r = p.add_run('54 号　Δ(T) 判据与判别力门槛')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('一条正确、干净、但拿不起来的等价形式')
set_run_font(r, cn='楷体', size=12)

para('一句话：Δ(T) = N(T) − N_Ξ(T) 是一个严格的 RH 等价形式，它不需要构造测度、不需要正性泛函、'
     '不需要算子，只需要数两串零点。正因为它这么干净，才值得写下来；也正因为它这么干净，'
     '它的判别力完全暴露——Δ 在第一个偏线零点之下恒为零，而那个位置已知高于 10¹³。'
     '本文把这个判据写清楚，把它失效的三重门槛算出来，然后封条归档：它是尺子，不是钥匙。')

heading('1　为什么值得单独写一份')

para('这个判据本是上一轮讨论里被否掉的一个提法的副产品。原始提法是：画 Hankel 或 Jacobi 矩阵的谱，'
     '算到 N = 50 或 100，看经验谱分布是否逼近 Riemann–von Mangoldt 的零点计数；若完全吻合，'
     '就得到一个测度论的 RH 等价形式。')

para('这个提法有三处问题，第二、三处已在讨论中说过，这里只记结论：一是要画的对象错了，'
     'Hankel 矩阵的特征值不是零点，三对角 Jacobi 矩阵的才是；二是“越来越密集地逼近”是 Gauss 求积的构造定理，'
     '不是发现；三是“完全吻合”不构成判据，因为 ν 的定义里已经含了零点。')

para('但那次讨论里有一个东西是干净的，就是“计数差”。把它从“分布吻合”这个含混的说法里剥出来，'
     '可以得到一个不含任何待构造对象的等价形式。它值得单独成文，原因不在它能用，而在它能封路——'
     '以后谁再想沿“谱分布吻合”这个方向走，先要跨过本文算出来的三个数。')

heading('2　先把三个对象分开')

para('这场讨论里最容易被混为一谈的是三个谱，它们的地位完全不同。')

para('一，Hankel 矩阵 H，元素 H_(ij) = m_(i+j)。它是单项式在测度下的 Gram 矩阵，正定，谱落在 (0, ‖H‖) 内。'
     '它的特征值与零点没有对应关系，随 N 变化剧烈。拿它画图会得到一串看上去合理、实际无意义的数。', indent=True)

para('二，Jacobi 矩阵 J，三对角，对角元 aₙ、次对角元 bₙ，由 H 的 Cholesky 分解或 Lanczos 三对角化得到。'
     '它的特征值才是 N 点 Gauss 节点，才是 1/√ 之后落在 γₖ 上的那批数。53 号的全部节点都来自 J。', indent=True)

para('三，节点本身。它们是 u = y/y₁ 尺度上的特征值，yₖ = 1/γₖ²。'
     '“谱分布逼近零点计数”这句话，如果指 J 的特征值，那是构造定理；如果指 H 的特征值，那是错的。', indent=True)

para('所以第一个动作是把对象钉死：本文只谈计数，不谈谱。')

heading('3　计数函数的三层结构')

para('设 ρ 遍历 ζ 的非平凡零点，计重数。定义两个计数：')

para('N(T) = #{ρ : 0 < Im ρ ≤ T}', indent=True)

para('N_Ξ(T) = #{t : 0 < t ≤ T, Ξ(t) = 0}', indent=True)

para('其中 Ξ(t) = ξ(1/2 + it)，ξ(s) = ½·s(s−1)·π^(−s/2)·Γ(s/2)·ζ(s)。'
     'Ξ 是整函数，其实零点 t = γ 恰好对应临界线上的零点 ρ = ½ + iγ。')

para('第三个量是两者之差：')

formula('Δ(T) = N(T) − N_Ξ(T)', size=12)

para('这三个量的地位不一样。N(T) 是标准对象，Riemann–von Mangoldt 给的是它的渐近式；'
     'N_Ξ(T) 是 53 号那套闭环能算的东西，只不过只算到 γ₂₂ = 82.9104；Δ(T) 是它们的差，是本文的主角。')

heading('4　判据的严格陈述')

para('先把结论写出来，再证明它是真的，最后说明它为什么用不了。')

para('命题。对任意 T > 0，Δ(T) ≥ 0；且 Δ(T) ≡ 0 对一切 T 成立，当且仅当 RH 成立。')

para('证明分两步。必要性：若 RH 成立，全部非平凡零点都在 Re = ½ 上，Ξ 的零点与全部零点一一对应（计重数），故 Δ ≡ 0。')

para('充分性：若 Δ(T) = 0 对某个 T 成立，则 0 < Im ρ ≤ T 内没有偏线零点；'
     'Δ ≡ 0 则整个上半开平面内没有偏线零点，即 RH。')

para('这个证明只有三行，正是它的优点：不需要构造任何东西，不需要验证任何不等式。')

para('但有一个容易被忽略的技术点，它决定了 Δ 的取值不是任意整数。设 ρ 是一个偏线零点，'
     'Re ρ = σ ≠ ½，Im ρ = γ ∈ (0, T]。那么 1 − ρ̄ 也是零点，且 Im(1 − ρ̄) = γ、Re(1 − ρ̄) = 1 − σ ≠ ½。'
     '所以它同样落在 (0, T] 内，且与 ρ 不同。于是')

formula('Δ(T) ∈ {0, 2, 4, 6, …}', size=12)

para('Δ 的量子是 2，不是 1。这一点在判读数值时必须记住：Δ 从 0 跳到 2，中间没有 1。'
     '这也意味着任何小于 2 的计数误差都可能把“有偏线零点”读成“没有”。')

heading('5　Δ 的四个性质')

para('一，非负。由定义直接得到，不需要 RH。', indent=True)

para('二，单调不减，是右连续的阶梯函数，每条台阶高度为 2。', indent=True)

para('三，在每个零点处不跳。注意 Δ 定义在零点计数上，N 与 N_Ξ 在临界线零点处同时加一，'
     '互相抵消，所以 Δ 只在偏线零点处跳变。这一点很重要：它意味着 Δ 是一个“只记录异常”的量。', indent=True)

para('四，Δ(T) = 0 对所有 T ≤ T₀ 成立，其中 T₀ 是第一个偏线零点（若存在）的纵坐标。'
     'T₀ 不存在当且仅当 RH 成立。', indent=True)

para('第四条是全文的关键，也是这条判据的墓志铭。它把“能不能判 RH”换成了“能不能跨过 T₀”，'
     '而后者的难度不比前者低。')

heading('6　判别力门槛：三重')

para('要把 Δ 当成工具用，需要同时跨过三道门槛。任何一道跨不过，判据就停在“正确但无用”的位置。')

heading('6.1　第一道：原理门槛', level=3)

para('必须算到 T > T₀。若 RH 成立，T₀ 不存在，Δ ≡ 0，判据永远给“符合”，无信息；'
     '若 RH 不成立，T₀ 是某个有限数，但它的位置未知。公开的数值验证已经把 RH 推到 10¹³ 以上，'
     '所以 T₀ > 10¹³ 是可以安全假定的下界。')

para('这一条的残酷之处在于：它使 Δ 的判别力等于“你是否已经站在第一个反例之上”。'
     '在到达那个点之前，Δ ≡ 0 与“什么都没发生”在数值上不可区分。')

heading('6.2　第二道：精度门槛', level=3)

para('N(T) 不能用渐近式代替。Riemann–von Mangoldt 的渐近式是')

formula('N(T) ≈ (T/2π)·log(T/2π) − T/2π + 7/8', size=11)

para('它的误差项是 O(log T) 量级的振荡，来自 S(T) = (1/π)·arg ζ(½ + iT)。在小 T 这个振荡并不小。表 1 是实测。')

caption('表 1　渐近式与精确计数之差（精确计数用 500 个零点的缓存直接数）', keep=True)
table([
    ('T', 'N 精确', 'N 渐近', '差'),
    ('20', '1', '1.377', '+0.377'),
    ('50', '10', '9.423', '−0.577'),
    ('84', '22', '22.171', '+0.171'),
    ('100', '29', '29.002', '+0.002'),
    ('150', '52', '52.746', '+0.746'),
    ('200', '79', '79.193', '+0.193'),
    ('300', '138', '137.712', '−0.288'),
    ('500', '269', '269.587', '+0.587'),
    ('811', '499', '499.154', '+0.154'),
], widths=[2.4, 3.6, 3.6, 3.6], aligns=[C, R, R, R], font=9)

para('看这列差：它不收敛，也不单调，在 ±0.75 之间来回摆。T = 100 那一格是 0.002，纯属巧合；'
     'T = 150 又跳到 0.746。所以渐近式不是一个“大 T 就好”的近似——它永远带着 log T 量级的抖动。')

para('这个抖动与 Δ 的量子 2 相比并不小：0.75 已经超过 2 的三分之一。若真有一对偏线零点使 Δ = 2，'
     '在抖动 −0.75 的格点上，实测差会是 1.25，四舍五入可能落到 1，也可能落到 2。'
     '换句话说，用渐近式做 Δ，在临界情形下会误判。')

para('所以第二道门槛是：必须用精确的 N(T)，即 θ(T)/π 加 S(T) 的连续分支。而 S(T) 的精确计算在大 T 需要'
     'Riemann–Siegel 的 O(T^(1/2)) 次运算，本身就不是廉价对象。')

heading('6.3　第三道：规模门槛', level=3)

para('这是最硬的一道。要跨过 T₀ > 10¹³，需要 N_Ξ 覆盖到 10¹³，而按 53 号的转换率 N_eff ≈ 0.44 N，'
     '需要 N ≈ 2.3 N(T) 阶。表 2 把这件事算成数字。')

caption('表 2　T = 10¹³ 时的规模', keep=True)
table([
    ('量', '数值'),
    ('N(10¹³)', '4.31 × 10¹³'),
    ('所需阶数 N ≈ 2.3 N', '9.92 × 10¹³'),
    ('所需矩数 ≈ 2N', '1.98 × 10¹⁴'),
    ('抵消比所需位数 4.2 n', '4.17 × 10¹⁴'),
    ('eigh 运算量 N³', '≈ 10⁴¹'),
    ('10¹⁸ flops/s 下的耗时', '≈ 10¹⁶ 年'),
], widths=[7.4, 8.4], aligns=[L, R], font=9)

para('最后一行值得单独看一眼。10¹⁶ 年是宇宙年龄的百万倍。这不是“算力不够，等以后”，'
     '是“这条路在原理上就不作为工具”。')

para('三道门槛叠起来：原理上要跨 T₀，精度上要避开 log T 抖动，规模上要 10¹⁴ 阶。'
     '三道里任何一道都足以单独封死，三道同时存在，说明这个判据的结构性地位是“定义”，不是“算法”。')

heading('7　数值现状：T < 83 的 Δ ≡ 0 没有信息')

para('按 53 号的结果，N = 50 给出 22 个有效节点，最远到 γ₂₂ = 82.9104。用 500 个零点的缓存直接数，'
     'N(82.91) = 22；用 53 号的节点数，N_Ξ(82.91) = 22。差为零。')

para('这个零是对的，但它不提供任何信息。理由在 6.1 节已经说了：RH 已被验证到 10¹³，'
     '所以 10¹³ 以下的 Δ 必然为零，这是事先保证的，不是测出来的。')

para('不过这一格的核对仍有价值，只是价值不在 RH，而在闭环本身：它证明 53 号算出的 22 个节点'
     '确实是前 22 个零点，不多一个、不少一个。'
     '如果 N_Ξ 算成 21 或 23，说明节点提取有系统偏差；现在是 22 对 22，说明闭环在计数层面是准的。')

para('顺带一个数字：N_asy(82.91) = 21.7225，与精确值 22 差 0.2775。'
     '这个差就是 S(T) 在该点的值，也正好是 6.2 节那个抖动的实例。')

heading('8　和另外三条等价形式的对照')

para('我们这条线上先后出现过四个“等价形式”。把它们放在一起看，会发现一个规律：逻辑越干净，越拿不起来。')

caption('表 3　四条路的逻辑强度与可执行性', keep=True)
table([
    ('形式', '陈述', '逻辑', '可执行性', '堵在哪'),
    ('Weil 正性', 'W(f) ≥ 0 对所有 f', '等价', '强，W 可算', '下确界恒为 0（49 号）'),
    ('(I.29) 代数', '(M) 与 RH 代数等价', '等价', '弱，要造 (M)', '造不出 (M)（45 号）'),
    ('Ξ 矩到节点', '从 Ξ 读零点', '单向', '强，已到 22 个（53 号）', '只读临界线，缺口不可见'),
    ('Δ(T)', 'N − N_Ξ ≡ 0', '等价', '极弱', '要 T > T₀ > 10¹³'),
], widths=[2.4, 4.4, 1.6, 4.0, 4.0], aligns=[L, L, C, L, L], font=8.5)

para('这张表是本文真正的产出。四条路的逻辑强度排序是：Δ 与 (I.29) 并列最强（都是严格等价，且 Δ 不需要构造任何对象），'
     'Weil 正性次之（等价但需要一个对所有 f 成立的不等式），Ξ 矩最弱（单向，只读临界线上的零点）。')

para('可执行性的排序正好反过来。Δ 不需要构造，但也因此没有任何中间量可以近似、可以截断、可以“先算一部分看看”。'
     '它要么精确到 T，要么等于零。而 Weil 正性至少可以取样、可以找最坏 g（虽然 49 号证明下确界恒为 0）；'
     'Ξ 矩可以逐阶推进（虽然只给 22 个点）。')

para('Δ 的干净是它唯一的长处，也是它唯一的短处。')

heading('9　判词')

para('五句。')

para('一，Δ(T) = N(T) − N_Ξ(T) 是一个严格的 RH 等价形式，证明只有三行，不需要构造测度、正性泛函或算子。'
     '在这个意义上它比 45 号、49 号那几条都干净。', indent=True)

para('二，Δ 的量子是 2 不是 1，因为偏线零点 ρ 与 1 − ρ̄ 同时落在上半平面。判读时任何小于 2 的误差都可能翻转结论。', indent=True)

para('三，它的判别力等于“是否已算到 T₀ 之上”，而 T₀ > 10¹³。在此之前 Δ ≡ 0 与“什么都没发生”不可区分。'
     '这是原理性障碍，不是工程问题。', indent=True)

para('四，规模上封死：需 9.9 × 10¹³ 阶、2 × 10¹⁴ 个矩、4 × 10¹⁴ 位精度、10⁴¹ 次运算、10¹⁶ 年。'
     '所以这条判据不能作为工具使用，只能作为定义。', indent=True)

para('五，它仍然值得写下来，作用是把“谱分布吻合”这个提法彻底封掉：既然最干净的版本都拿不起来，'
     '那些夹着构造误差的版本只会更差。以后要动这个方向，先跨过本文表 2 的三个数。', indent=True)

heading('10　未核')

para('六条。', before=4)

para('一，Δ 的量子为 2 的论证假设 ζ 没有实零点。这一点是标准结果，但本文没有给出独立核对，也没有处理多重零点时的重数细节。', indent=True)

para('二，第二道门槛只给了量级：S(T) 的精确计算是 O(T^(1/2))。没有实测在 10¹³ 处算一次 N(T) 需要多久，'
     '也没有讨论用 Riemann–Siegel 主式加修正项的可行精度。', indent=True)

para('三，10¹³ 这个下界引自公开的验证高度，本文没有独立核算它的出处与口径（是否计重数、覆盖到多少个零点）。'
     '若实际验证高度不同，表 2 的数字要按 N(T) 重算。', indent=True)

para('四，若 RH 成立，T₀ 不存在，则第三道门槛永远达不到；但“RH 成立”与“T₀ 极大”在数值上无法区分。'
     '本文没有讨论这个不可区分性本身能否构成某种判据。', indent=True)

para('五，表 1 的 N 精确值用 500 个零点的缓存直接数，覆盖到 T = 811。超过 811 的精确计数没有算，'
     '所以表 1 只说明小 T 的抖动，不说明大 T 的抖动幅度是否仍为 O(log T)。', indent=True)

para('六，Δ 与 53 号的 N_eff 只有定性连接（22 个节点覆盖到 82.91，与 N(82.91) = 22 对上），'
     '没有定量刻画“若有一对偏线零点，N_eff 会怎样表现”。这个定量刻画可能是本文之外唯一还有一点价值的方向。', indent=True)

para('支撑材料：_probe_58_gap.py（渐近式与精确计数之差、10¹³ 规模估算）、_probe_47_gammas.json（500 个零点，'
     '用于 N 精确计数）、_probe_57n_solve.py 与 _probe_57n_n50.json（53 号的 22 个节点）。')

doc.save(OUT)
print('saved', OUT)