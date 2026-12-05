# -*- coding: utf-8 -*-
"""生成 45 号 docx：(M) 的等价性来自代数而非估计——审计 Part II §4-5"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\45_(M)的等价性来自代数.docx'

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
    pf.space_before = Pt(3)
    pf.space_after = Pt(3)
    pf.line_spacing = 1.3
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    set_run_font(r, cn='宋体', size=size)
    return p


def caption(text, before=4, after=3):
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


def shade(cell, color='D9D9D9'):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), color)
    tcPr.append(shd)


def table(rows, widths=None, header=True, aligns=None):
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
            set_run_font(r, cn='宋体', size=10.5, bold=(i == 0))
            if header and i == 0:
                shade(cell)
    return t


L = WD_ALIGN_PARAGRAPH.LEFT
C = WD_ALIGN_PARAGRAPH.CENTER
R = WD_ALIGN_PARAGRAPH.RIGHT

# ================= 正文 =================
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(8)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('45 号　(M) 的等价性来自代数而非估计')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('审计 Part II §4–5：账本里没有反向不等式，出口在恒等式')
set_run_font(r, cn='楷体', size=12)

para('一句话：把 §4–5 的十一条逐条标出方向之后，得到一件比 44 号更硬的事——(M) 不是“蕴含”RH，是与 RH 等价，而这个等价不经过任何估计，只用 (I.29) 的一行代数：R 的四个和项里已有三个被 Estimate B 无条件压在 x^{1/2+ε}，剩下的一个就是 G 本身。R 的分解里没有松量可榨。所谓 (M) 的“深度”，不是它难，是它与目标同一个式子。')

heading('1　问题：不是再拆一层，是给这条链做判决')
para('此前四十四篇，绝大多数在 (M) 的内部做显微。上一轮定下的判据是：不能改变“我们相信什么”的就不写。按这条，本轮不做新的内部拆分，只做一件有限的事——把从 (M) 到 Estimate A 这一段（§4–5，以及 §I.6 的复述）全部逐式过一遍，给每个不等式标方向，然后回答一个问题：')
para('在这套装置里，除 AM–GM 之外，还有没有第二条“免费”的、方向相反的不等式？', indent=True)
para('有，则存在真正的夹击，RH 有路可走；没有，则这条路在结构上不可能给出上界，可以判死。两个答案都是结果，所以这件事值得做，且只值得做一次。')
para('结论是“没有”，而且原因不是“难”，是代数。')

heading('2　账本：§4–5 的十一条，逐条标方向')
para('“免费”指不依赖 (M)、B、C 这些未证或半证输入。表 1 是按源稿顺序的全部条目，没有省略。')
caption('表 1　§4–5 的不等式与恒等式清单')
table([
    ('序', '位置', '内容', '类型', '方向'),
    ('1', '§4.1 (II.10)(4.1)', 'c(r) 与 P 的定义', '定义', '—'),
    ('2', '§4.3 (4.2)', 'M = a log a −(1−γ+c_χd −⟨log w⟩)', '定义', '—'),
    ('3', '§4.3 (II.15)', 'ℰ 的未归一误差估计（取自 [6]）', '假设', '上界'),
    ('4', '§4.3 (II.16)', '除以 B = hmbδ/2，拆成四项', '纯代数', '—'),
    ('5', '§5.1 (5.1)(5.2)', 'S_i 与 R_i 的精确分解式', '恒等', '—'),
    ('6', '§5.1 (5.3)', 'ΣC_i = −1−γ+c_χd；P−M = Σw_iR_i', '恒等', '—'),
    ('7', '§5.3 (II.22)(5.4)(5.5)', '对 u 平移求平均（CRT 计数）', '恒等', '—'),
    ('8', '§5.4 (5.6)', 'Estimate C：|G_χ(y)| ≤ y·e^{−κx^{ε/8}}', '上界', '小'),
    ('9', '§5.4 (II.25)(II.26)', '非特异格与权重扰动，配 Chebyshev', '上界', '小'),
    ('10', '§5.4 (5.7)', '均值 = B·R_{q,d}(x) + O(B(1+log x))', '恒等＋误差', '—'),
    ('11', '§4.3 末句', '“Their balance occurs at √x”', '设计陈述', '下界（对预算）'),
], widths=[1.0, 4.4, 6.6, 2.4, 2.1], aligns=[C, L, L, C, C])
para('十一条里，四条是定义或恒等，五条是上界，一条是假设，只有第十一条带“下”。而第十一条约束的不是任何对象，是预算：它说的是“这套预算压不到 √x 以下”，不是“某个东西 ≥ √x”。', before=4)
para('源稿自己承认没有夹住。§5.4 末（txt 1947 行）原文：')
formula('“With (M), this gives R_{q,d}(x) ≤ ℰ/B + O(1+log x), proving (A).　Only an upper bound follows.”', size=10.5)
para('所以“两半相夹”这个说法必须彻底放弃。现在是“一条等式加一个上界”，而等式里恰好含未知量。')
para('顺带记下源稿对 AM–GM 的自述（§4.3 末，txt 1736 行）：“A cost incurred once yields x/m after division, while the lattice comparison incurs a cost of order m after division. Their balance occurs at √x.” 这句话是设计目标，不是证明结论：构造是按“落在 √x”倒推出来的，所以 1/2 从一开始就在图纸上，而不在定理里。')

heading('3　等价性：R 的分解里没有松量')
para('上一节是账。真正决定性质的是下面这一行，它不属于任何估计，属于代数。')
formula('R_{q,d}(x) = G(x) + G_{χ_q}(x) − G_{χ_d}(x) − G_{χ_q χ_d}(x)　　(I.29)', size=11)
para('四个和项，谁控制谁，见表 2。')
caption('表 2　R 的四个和项与各自的控制来源')
table([
    ('和项', '系数', '由谁控制', '可得指数'),
    ('G(x)', '+1', '无。这就是 (M) 的内容', '待证，需 1/2'),
    ('G_{χ_q}(x)', '+1', 'Estimate B（Thm III.1.1(d)）', '1/2 + ε/2'),
    ('G_{χ_d}(x)', '−1', 'Estimate B（同上）', '1/2 + ε/2'),
    ('G_{χ_q χ_d}(x)', '−1', 'Estimate B（同上）', '1/2 + ε/2'),
], widths=[3.6, 2.0, 7.4, 3.6], aligns=[L, C, L, C])
para('表 2 不是整理，是判决书。四个和项里三个已贴在 x^{1/2}，而且不是靠估计贴上去的，是靠“从巨大集合里挑一对 q, d”——B 的机制是随机选取加二阶矩：和式小由对模的平均给出，尾巴小由零点盒给出，引用的 Q1 至 Q4 全是经典定理。于是：', before=4)
formula('|G| ≤ R + 3x^{1/2+ε} ,　　R ≤ |G| + 3x^{1/2+ε}', size=11)
para('两式合起来，在同一 ε-幂次口径下：')
formula('(M)　⇔　R_{q,d}(x) ≤ x^{1/2+O(ε)}　⇔　|G(x)| ≤ x^{1/2+O(ε)}　⇔　RH', size=11)
para('不是“蕴含”，是等价；而且三个箭头里没有一个用到新的估计——第一个用三角不等式，第二个用 (I.29)，第三个用 §I.1。')
para('还有一条文本证据比推理更硬。Thm III.1.1 的条件原文是：“Let ξ be a Dirichlet character modulo M and let (i,j) ∈ {0,1}², (i,j) ≠ (0,0).” 也就是说，B 的定理陈述明文把 (i,j) = (0,0) 排除在外——而 (0,0) 恰好给出 ζ 的那一项，恰是 G 本身。定理自己把目标挖掉了，只保证另外三块。这不是笔误，是这套架构的必然：你能“挑”模数，所以你能让扭曲和落在 √x；你挑不掉 ζ。')
para('由此得到三条推论，都只能这样走，没有别的走法：')
para('一，改进 B 或 C 完全无助于 (M)。它们已经贴在 x^{1/2}，再压低也压不动一个必须 ≤ √x 的和。', indent=True)
para('二，削弱 (M) 不可能。低于 √x 仍是 RH；高于 √x 只剩 β > c 的条带，即 44 号 c = κ/(1+κ) 那条路。中间没有第三档。', indent=True)
para('三，任何“先把三项弄得更准，再让第四项跟着下来”的策略，都被 (I.29) 的系数结构封死：三项更准只会让 R 的上界更贴近 4x^{1/2+ε}，不会让 R 变小。R 变小需要的恰恰是四项之间的抵消，而抵消的量就是 G。', indent=True)

heading('4　三个旧现象是同一个事实的投影')
para('把这一行代数摆在前面，此前三篇看起来零散的发现立刻合成一条：')
para('42 号：间隙在极值构型处归零（T = W·I）。那不是“某个不等式恰好取等”，是“四个和项里三个贴在上界、和必须落在 R 处”的最小规模版本。', indent=True)
para('41 号：e 与 u 的信息不相交，(E1)(E2) 给不出 (d)。因为 (d) 属于目标那一侧，而 (E1)(E2) 属于另一侧——中间隔着的就是 G。信息不相交不是技术缺陷，是两侧本来就在等式两端。', indent=True)
para('43 号：两处瓶颈方向相反，不存在统一最坏构型。因为收敛必须靠符号抵消，而符号结构（G 的系数 +1）正是未知量；没有统一最坏构型，等于说“这件事不由参数决定，由符号决定”。', indent=True)
para('三篇各自的判词都对，但都只看到了局部。合起来是同一句话：这套装置内部全是恒等与同向上界，没有可榨的松量。这解释了一个此前只是现象的事实——为什么四十三篇里没有一篇能真的往前走。')

heading('5　自订正：关于 Estimate B')
para('上一轮我把 Estimate B 列为未决问题，怀疑它落在 “conditionally on hypothesis (B)” 那条指数界上，并据此说“若如此则论文缺两条”。这条判断是错的，撤回。')
para('读 §III.1 之后，机制是清楚的：从巨大集合里随机选 q，再随机选 d，证“大多数选择都行”。两个条件各自够——和式小，由对模的二阶矩（大筛）给出；尾巴小，由零点盒加零点密度给出。引用的四条是 Landau–Page 无零点区（含唯一实零点）、Thorner–Zaman 的大模数素数定理（Linnik 型）、Montgomery 零点密度、Landau 引理下的对数导数界。全部是经典结果，与 RH 无关。')
para('而且 B 必须依赖“模数远大于 x”：正因为 q ≫ x，特征在 n ≤ x 上足够正交，大筛才给出 √x 这个最优阶。这是全文真正的技术内核。我此前担心“模数大于 x，不落在经典无零点区的常规范围”，方向反了——正因为模数大，才不需要无零点区来给 √x；无零点区只用在小尺度那块（Estimate C）和尾巴上。B 本身是干净的。')
para('唯一还没核的是“对所有 y ∈ [Y, Y^A] 一致”的 sup 版本（离散化加并集界）。这是技术细节，不是缺口，暂记未核。')

heading('6　出口：换恒等式，不是换估计')
para('既然 R 的分解里三项已在地板、第四项就是目标，那么“把缺的那一半写成可计算的量”这句话，在特征展开的框架里不可能实现。障碍可以精确指出：')
formula('(1+χ_q)(1−χ_d) = 1 + χ_q − χ_d − χ_q χ_d', size=11)
para('任何这种乘法特征展开，都会让 ζ（即常数项 1）以系数 +1 出现。于是“转移”论证里 ζ 永远在亏损的那一侧：你要证的量，被展开式自己留在了外面。这不是巧合，是展开式的结构。')
para('所以出口是：换一个恒等式，让权重不是特征乘积。')
para('具体一点。特征展开的做法是先按 (1−χ_d) 把素数分到格子里，这一步注定把 ζ 单列。若改用筛法权重（Selberg 上界筛、Buchstab 型迭代筛），权重不再是任何特征的乘积，余项也就不是某个 G_χ，而是“被筛掉的那部分”——它没有 ζ 这个单点，因此没有“目标以系数 +1 出现”的问题。')
para('这条出口是可否证的，这是我把它写下来的理由：要么在小规模上能把同一个表用筛法权重重算、观察 ζ 是否仍单独出现；要么证明任何“乘法特征展开加平移平均”的架构都无法给出与 G 无关的余项。前者是计算，后者是定理。两者都比继续拆 (III.69) 有信息量。')

heading('7　未核与判词')
para('未核三项，明确标出：')
para('一，B 的 sup 版本（对 y 一致）的技术细节，只读了机制与引用，未逐式核。', indent=True)
para('二，§6.1–6.10 未逐式过。那是 (M) 的来源，不是 §4–5 的消耗；本轮的判决只覆盖消耗侧，不覆盖构造侧。', indent=True)
para('三，筛法权重能否真的避开 +1 系数，目前只是构想，未做任何计算。', indent=True)
para('判词两句。')
para('第一句，给这条链：它不是“还没证出来”，是“证出来也不省力”——因为它与目标同一个式子。这条链的全部算术内容集中在一处，而那一处与 RH 等价；等价性是代数的，不是估计的，所以不存在“把 (M) 内部拆细再证”的路。这个判断到此为止，不必再验。')
para('第二句，给下一步：从“改进估计”转向“更换恒等式”。前者的每一分投入都在原地，后者的第一分投入就可能改变结构。上一轮提出“审计已证段落、找出反向不等式”，本轮做完了，答案是零；那么剩下的唯一有活性的方向，就是第 6 节那一条。')

doc.save(OUT)
print('saved', OUT)