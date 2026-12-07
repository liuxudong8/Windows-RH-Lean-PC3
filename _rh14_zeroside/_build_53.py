# -*- coding: utf-8 -*-
"""生成 53 号 docx：两堵墙的分工"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\53_两堵墙的分工.docx'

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
r = p.add_run('53 号　两堵墙的分工')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('位数决定 Hankel 能不能解，矩数决定节点准不准')
set_run_font(r, cn='楷体', size=12)

para('一句话：52 号说“第二层墙在 N = 20 没出现”，这句话是对的，但没说出第二层墙长什么样。'
     '这一轮把它撞了三次——N = 26 时 80 位精度下整组 Jacobi 参数一次性崩掉，Hankel 变成非正定；'
     '把位数拉到 200，同一条 n=26 复活，一路推到 N = 40；把位数再拉到 400、矩加到 100 个，推到 N = 50。'
     '三次下来，结论不是“墙被推开了”，而是“这里其实有两堵墙，它们管的事完全不同”：'
     '位数决定 Hankel 能不能求逆，矩数决定节点能准到第几个。'
     '后者就是 52 号那条“每四个矩一个机器精度点”的背面，实测比率为 N_eff ≈ 0.44 N。')

heading('1　52 号停在哪')

para('52 号的第 8 节写的是：四十个矩、N = 20，前五个零点到双精度极限，第八个到 3.6 × 10⁻⁷，'
     '二十乘二十的 Hankel 全程正定，所以第二层墙在 N = 20 尚未出现。第 10 节第一条把 N = 25 列为未核，'
     '并预期“第一次真正探到墙的位置”。')

para('这一轮从 N = 25 接着往上走，撞到的东西比预期干脆得多：不是误差慢慢变大，是某一阶之后整组参数同时失效。'
     '这种形态本身是一条信息，说明限制不在“算得不够细”，而在某个会被整体摧毁的量上。')

heading('2　撞墙：n = 26')

para('先按 52 号的配置把阶数往上推。采样取 M = 4096、半径 R = 12、六十个矩、工作精度 150 位、'
     '每个采样点以 80 位十进制保存。表 1 是 n = 23 到 27 的实况。')

caption('表 1　80 位下的前四十阶（M = 4096，R = 12）', keep=True)
table([
    ('n', 'norm2', '抵消比', 'b_n'),
    ('23', '5.53e−64', '6.84e64', '0.0143409'),
    ('24', '1.34e−67', '2.99e68', '0.0155667'),
    ('25', '3.04e−71', '1.40e72', '0.0150521'),
    ('26', '7.95e−73', '4.89e73', '0.1617810'),
    ('27', '−7.64e−72', '4.68e73', '非正定'),
], widths=[1.4, 3.6, 3.6, 3.6], aligns=[C, R, R, R], font=9)

para('表里的“抵消比”是 Σ|cᵢcⱼm_(i+j)| 与 |norm2| 之比，也就是算 norm2 时被抵消掉的数量级。'
     '它从 n = 1 的 3.8 一路涨到 n = 25 的 1.4 × 10⁷²，n = 26 是 4.9 × 10⁷³。')

para('n = 26 有两个坏信号。一是 b₂₆ 从 0.01505 跳到 0.16178，十倍；二是 n = 26 的 norm2 比 n = 25 只降了 38 倍，'
     '而前面每级稳定降 40 倍左右，这一级的比值偏到 11 倍以外。到 n = 27，norm2 直接变成负数。')

para('负的 norm2 在数学上不可能：正交多项式的范数平方恒正。它出现只有一个意思——这个数已经不是那个量了，'
     '是抵消把误差放大到超过了本数。表 1 的最后一列写“非正定”，实际跑的时候 lu_solve 不报错、不抛异常，'
     '它照常返回一组系数，只是这组系数已经无意义。这是最危险的一类失败：程序不喊，结果全错。')

para('把这条和 52 号的判词对起来看：52 号说第二层墙是“Hankel 逆映射的条件数”。这个说法方向对，'
     '但把两件不同的事混在一个词里了。条件数决定“误差被放大多少倍”，而能不能算出来还取决于“本数有多少位可用”。'
     '表 1 里 10⁷³ 的抵消比，用的正是 80 位保存的矩——差额就出在这里。')

heading('3　移墙：同一个 n，换位数')

para('如果上面的判断成立，那么不改算法、不改采样、不改阶数，只把每个采样点从 80 位提到 200 位，'
     'n = 26 就应该回来。表 2 是结果。')

caption('表 2　80 位与 200 位的同一段（M = 4096，R = 12）', keep=True)
table([
    ('n', 'b_n（80 位）', 'b_n（200 位）', 'norm2（200 位）', '抵消比（200 位）'),
    ('24', '0.0155667', '0.0155667', '1.34e−67', '2.99e68'),
    ('25', '0.0150521', '0.0145677', '2.84e−71', '1.50e72'),
    ('26', '0.1617810', '0.0123409', '4.33e−75', '1.04e76'),
    ('27', '非正定', '0.0127801', '7.07e−79', '6.66e79'),
    ('39', '—', '0.0079446', '1.54e−127', '4.83e128'),
], widths=[1.4, 3.4, 3.4, 3.4, 3.4], aligns=[C, R, R, R, R], font=8.5)

para('三件事。')

para('一，n = 26 的 b 从 0.1617810 回到 0.0123409，n = 27 从负 norm2 回到 7.07 × 10⁻⁷⁹，整段恢复正定。'
     '一路推到 n = 39，抵消比 4.8 × 10¹²⁸，仍然为正。所以“崩”这个动作确实由位数触发，不是由阶数本身触发。', indent=True)

para('二，80 位在 n = 25 就已经偏了，只是没崩。同一格 b₂₅ 在 80 位下是 0.0150521，在 200 位下是 0.0145677，'
     '差 3.2%。n = 26 的十倍才是显式的崩塌。这说明失效是渐进的、先失真后失效，不是某一天突然坏掉。', indent=True)

para('三，200 位这一段的抵消比一直涨到 10¹²⁸ 而没出事，说明“够不够”不是看抵消比的绝对值，是看它和可用位数的差。'
     '80 位时 10⁷³ 的抵消比只剩下 7 位净空，所以崩；200 位时 10¹²⁸ 还剩 72 位净空，所以稳。', indent=True)

para('这一节给出一条可以写下来的经验线。以 n = 25 崩于 72 位净空、n = 39 稳于 200 位净空、n = 49 稳于 400 位净空三点拟合，'
     '累积抵消比约为每阶 4.2 个十进制位，即')

formula('所需位数 D(n) ≈ 4.2 n − 33', size=11)

para('或等价地，D 位能解到 n ≈ D / 4.2 + 8。这是三点经验拟合，不是定理；它的作用是把“要不要加位数”变成一个可算的判断，'
     '而不是每次去试。')

heading('4　全节点剖面：N = 40 的真实边界')

para('Hankel 不倒，不等于节点准。200 位下推 N = 40，把四十个节点全部拉出来，与已知的四十个零点逐个对照，'
     '得表 3。这一步是这一轮最关键的测量，因为前面几节的“成功”都只说明矩阵还能解，不说明解出来的是零点。')

caption('表 3　N = 40 的节点剖面（200 位，M = 4096）', keep=True)
table([
    ('节点', '相对误差', '节点', '相对误差', '节点', '相对误差'),
    ('x₁–x₁₄', '< 3e−16', 'x₂₀', '1.3e−04', 'x₃₀', '3.0e−01'),
    ('x₁₅', '1.1e−13', 'x₂₁', '3.6e−04', 'x₃₅', '1.2e+00'),
    ('x₁₆', '1.1e−11', 'x₂₂', '3.3e−03', 'x₄₀', '2.3e+01'),
    ('x₁₇', '7.8e−10', 'x₂₅', '6.1e−02', '', ''),
    ('x₁₈', '3.1e−08', '', '', '', ''),
    ('x₁₉', '1.6e−05', '', '', '', ''),
], widths=[1.8, 3.0, 1.8, 3.0, 1.8, 3.0], aligns=[C, R, C, R, C, R], font=8.5)

para('分界很清楚：x₁ 到 x₁₄ 全部低于双精度分辨，x₁₅ 到 x₁₇ 在 10⁻¹³ 到 10⁻⁹ 之间，x₁₈ 掉到 3.1 × 10⁻⁸，'
     '此后每一级放大约一到两个数量级，到 x₄₀ 已经不是“不太准”——算出来是 2918.7，真值是 122.947，差 23 倍。')

para('这里有一个容易看漏的地方：x₁₄ 的误差随 N 改善得非常漂亮。同一格在 N = 20 时是 2.0 × 10⁻¹，N = 25 时 2.2 × 10⁻²，'
     'N = 30 时 9.0 × 10⁻⁶，N = 35 时 3.5 × 10⁻¹¹，N = 40 时 2.3 × 10⁻¹⁶。'
     '所以并不存在“第 14 个节点算不出”这种事，只存在“第 14 个节点需要多少个矩”。')

para('这条读法把整件事的性质改了。如果墙是硬边界，加矩不该改善已经越界的节点；实测是在改善，'
     '而且越界的节点也在一起改善。所以边界不是“某个节点的能力上限”，是“当前矩数所对应的分辨率”——它随 N 后移。')

heading('5　矩本身的独立检验')

para('上面全部结论都建立在“矩是对的”这个前提上。这个前提不能靠自洽性检查，必须用第二条完全不同的算法去对。')

para('好在有一条现成的：Ξ 的零点给出 log Ξ 的级数，而 p_j 就是这个级数的系数，')

formula('p_j = Σₖ γₖ^(−2j)', size=11)

para('这条式子只要零点表就够，不碰围道、不碰 zeta。用缓存的五百个零点（γₘₐₓ = 811.184）算出来，'
     '与围道矩逐阶比，得表 4。')

caption('表 4　围道矩与零点和的对照', keep=True)
table([
    ('j', 'p_j（围道）', 'p_j（零点）', '相对偏差', '五百点的截断尾部'),
    ('1', '2.310499e−02', '2.195620e−02', '5.2e−02', '4.3e−02'),
    ('2', '3.717260e−05', '3.717208e−05', '1.4e−05', '3.9e−05'),
    ('5', '3.213664e−12', '3.213664e−12', '1.8e−16', '1.6e−15'),
    ('10', '9.872165e−24', '9.872165e−24', '5.3e−29', '4.2e−33'),
    ('30', '9.610764e−70', '9.610764e−70', '1.6e−28', '1.9e−103'),
    ('50', '9.359728e−116', '9.359728e−116', '2.7e−28', '8.2e−174'),
    ('90', '8.877155e−208', '8.877155e−208', '4.8e−28', '1.6e−314'),
], widths=[1.2, 3.6, 3.6, 2.6, 3.2], aligns=[C, R, R, R, R], font=8.5)

para('读法有三层。')

para('一，j = 1 的 5.2% 偏差不是错，是截断。五百个零点漏掉的尾部按密度积分估为 4.3%，与实测 5.2% 同量级；'
     'j = 2 是 1.4 × 10⁻⁵，对上尾部的 3.9 × 10⁻⁵；j = 3 起两者都进 10⁻⁹。所以低阶的偏差量级完全由截断解释。', indent=True)

para('二，j ≥ 9 之后偏差锁在 5 × 10⁻²⁹ 到 5 × 10⁻²⁸，不再随 j 增长。这个数正好是零点表只存三十位十进制所允许的极限，'
     '所以它是“参照物不够准”，不是“围道算不准”。', indent=True)

para('三，j = 90 这一格，尾部的理论贡献已经到 10⁻³¹⁴，完全可以忽略，而偏差仍然是 4.8 × 10⁻²⁸。'
     '这排除了“高阶是截断在撑”的可能。', indent=True)

para('顺带一个更直接的核对：j = 100 只有 γ₁ 一项存活，p₁₀₀ 应等于 γ₁⁻²⁰⁰ 除以一。'
     '围道给 8.7605 × 10⁻²³¹，γ₁⁻²⁰⁰ 是 10⁻²³⁰·⁰⁶，即 8.7 × 10⁻²³¹。两者对得上。')

para('所以矩是干净的。第 2 到 4 节里所有的崩塌与偏离，全部发生在“矩→Hankel→Jacobi”这一段，不在矩本身。')

heading('6　N = 50：预期落空')

para('按第 3 节的拟合，400 位应该能解到 n ≈ 103，所以把矩加到 100 个、采样提到 M = 8192、保存 400 位，'
     '扫 N = 40 到 50。预期的读法是“位数的四倍能换来节点数的两倍”，即从 17 个推到 35 个左右。实测不是。')

caption('表 5　N = 50 的节点剖面（400 位，M = 8192，100 个矩）', keep=True)
table([
    ('节点', '相对误差', '节点', '相对误差'),
    ('x₁–x₁₉', '< 6e−16', 'x₃₀', '2.2e−02'),
    ('x₂₀', '2.6e−14', 'x₄₀', '5.1e−01'),
    ('x₂₁', '7.8e−13', 'x₅₀', '2.8e+01'),
    ('x₂₂', '6.5e−10', '', ''),
    ('x₂₃', '2.1e−08', '', ''),
    ('x₂₅', '7.0e−06', '', ''),
], widths=[2.4, 4.0, 2.4, 4.0], aligns=[C, R, C, R], font=9)

para('N = 50 的 Hankel 一路到 n = 49 全部正定，抵消比 5.6 × 10¹⁷²，b₄₉ 只有 12% 的小幅回弹，与前面 n = 37 到 39 的正常涨落同量级。'
     '所以第二堵墙在这里也没被撞到——但有效节点只有 22 个，不是 35 个。')

para('决定性的一格在表 6。200 位在 N = 40 上给出 17 个，400 位在 N = 40 上也给出 17 个，完全相同。')

caption('表 6　同一阶、两位数的对照', keep=True)
table([
    ('位数', 'N', '矩数', '10⁻⁹ 以内节点数', 'Hankel 是否为正'),
    ('200', '40', '80', '17', '是'),
    ('400', '40', '80', '17', '是'),
    ('400', '50', '100', '22', '是'),
], widths=[2.4, 2.0, 2.0, 4.6, 4.4], aligns=[C, C, C, R, C], font=9)

para('第二行是关键。如果位数在推动节点精度，200 到 400 之间应该看到变化；实测一格不动。'
     '所以“位数换节点”这条路走不通，上一轮那句“每节点约 10 位”的推论就此撤回。')

para('真正决定节点数的是矩数。三档放在一起：N = 30（60 个矩）给 11 个，N = 40（80 个）给 17 个，N = 50（100 个）给 22 个。'
     '比值 0.37、0.43、0.44，随 N 缓慢上升而不是常数。')

para('写成一个经验律：')

formula('N_eff ≈ 0.44 N，等价地每 2.3 个矩换一个 10⁻⁹ 节点', size=11)

para('0.44 只由这三档定，趋势是随 N 继续小幅上升，所以它更像一个“不低于 0.44”的下界，而不是精确常数。'
     '这一点在未核里单列。')

heading('7　两堵墙的分工')

para('把六节的事实并在一起，可以给出一张干净的分工表。')

caption('表 7　两堵墙各管什么', keep=True)
table([
    ('', '墙 A：位数', '墙 B：矩数'),
    ('管什么', 'Hankel 能否求逆', '节点准到第几个'),
    ('怎么触发', '抵消比超过可用位数时整段失效', '第 k 个节点需要约 2.3k 个矩'),
    ('失效形态', 'norm2 变负，程序不报错', '误差逐级放大，节点静默偏移'),
    ('80 位数', 'n ≤ 25', '—'),
    ('200 位数', 'n ≥ 39（实测上限未定）', 'N = 40 时 17 个'),
    ('400 位数', 'n ≥ 49（实测上限未定）', 'N = 50 时 22 个'),
    ('怎么推', '每阶多约 4.2 位十进制', '每点多约 2.3 个矩'),
], widths=[2.6, 6.7, 6.7], aligns=[L, L, L], font=8.5)

para('这张表解释了一个此前混在一起的现象：为什么 80 位在 N = 26 崩、200 位在 N = 40 不崩，'
     '但 200 位和 400 位在 N = 40 上又给出相同结果。前者是墙 A 在动，后者说明墙 B 与 A 无关。'
     '两堵墙不互相替代，只能各推各的。')

para('于是“要 35 个节点”变成一道算得出来的题：按墙 B，需要 N ≈ 80、160 个矩；按墙 A，解 80 阶需要约 300 位。'
     '现有的 8192 点采样对 c₃₂₀ 仍有余量（Nyquist 覆盖到 4096），所以缺的只是矩数和 Ps 的计算时间，不是新方法。')

heading('8　判词')

para('六句。')

para('一，撞墙是真的，撞的是位数。80 位下 n = 26 的 b 跳到十倍、n = 27 的 norm2 变负，抵消比 4.9 × 10⁷³ 对上 80 位的可用精度。'
     '失效是渐进的——n = 25 已经偏 3.2%——但崩塌是一次性的。', indent=True)

para('二，移墙也是真的。不改算法、不改采样，只把每个点从 80 位提到 200 位，n = 26 复活，n = 27 转正，一路到 n = 39 保持正定。'
     '所以“崩”由位数触发，不由阶数触发。', indent=True)

para('三，位数不推节点精度，这一条是这一轮的否证。200 位与 400 位在 N = 40 上都给 17 个节点，一格不差。'
     '上一轮由“80 位给 8 个、200 位给 17 个”外推出的“每节点 10 位”，撤回。', indent=True)

para('四，真正管节点的是矩数，实测 N_eff ≈ 0.44 N，即每 2.3 个矩换一个 10⁻⁹ 节点。'
     '三档数据 11/30、17/40、22/50 一致，且与 52 号“每两个矩一个点”同族。', indent=True)

para('五，矩完全正确。九十阶与零点独立和一致到 10⁻²⁸，偏差由零点表只存三十位解释；'
     'j = 1 的 5.2% 由五百点截断的 4.3% 解释；j = 100 与 γ₁⁻²⁰⁰ 对上。所有偏离都发生在矩之后。', indent=True)

para('六，两堵墙分工明确、不可互相替代：位数管可解性（每阶 4.2 位），矩数管分辨率（每点 2.3 个矩）。'
     '要把节点推到 35 个，两堵墙都得推，缺一不可。', indent=True)

heading('9　未核')

para('六条。', before=4)

para('一，N = 80 没做。要 160 个矩、约 300 位、约一小时机时。这是唯一能把 0.44 这个系数验证到 35 个节点的路径，'
     '本文停在 50。', indent=True)

para('二，4.2 这个系数是三点拟合。n = 25 崩于 72 位、n = 39 稳于 200 位、n = 49 稳于 400 位，'
     '三点连线给 4.2，但既没有理论依据，也没有中间点验证。若某一段的抵消增长变慢，外推会偏保守；变快则偏乐观。', indent=True)

para('三，0.44 也是三点拟合，且三档的比值在上升（0.37、0.43、0.44），趋势未收敛。'
     '把它写成常数只是为了有一个可用口径，实际应读作“不低于 0.44”。', indent=True)

para('四，200 位与 400 位在 N = 40 上完全一致，只核了这一档。N = 45、N = 50 没有做 200 位对照，'
     '所以“位数对节点无贡献”严格说只在 N = 40 成立。', indent=True)

para('五，N = 50 的尾部是“平滑偏离”还是“已有假节点混入”，没有分开判。x₅₀ 算 4162 而真值 143，差 28 倍，'
     '中间可能已经插入了不属于零点的节点。用节点计数法（真值邻域内是否有唯一的计算值）可以判，本轮没做。', indent=True)

para('六，M = 8192 对 N = 80 是否够，只做了 Nyquist 的算术核对（c₃₂₀ < 4096），没有测 c₃₂₀ 的实际衰减率。'
     '若衰减比 0.849 慢，混叠会在 400 位那一档先于位数墙出现。', indent=True)

para('支撑材料：_probe_57g_n30.py（80 位撞墙，M = 4096、N = 20 到 30）、_probe_57h_diag.py（抵消比与 b 序列诊断）、'
     '_probe_57i_hi.py（200 位重采样，N = 20 到 40）、_probe_57j_full.py（四十个节点的全剖面）、'
     '_probe_57k_xtest.py 与 _probe_57l_xtest2.py（零点和的独立检验）、_probe_57m_sample.py 与 _probe_57m_dft.py'
     '（M = 8192、400 位采样与递推 DFT）、_probe_57n_solve.py（N = 40 到 50 扫描）。'
     '矩缓存：_probe_57_p_n30.json、_probe_57_p_n40.json、_probe_57_p_n50.json；零点：_probe_47_gammas.json。')

doc.save(OUT)
print('saved', OUT)