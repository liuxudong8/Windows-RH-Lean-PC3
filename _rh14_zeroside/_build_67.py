# -*- coding: utf-8 -*-
"""生成 67 号 docx：事后复盘：我们在哪一步看错了"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\67_事后复盘_我们在哪一步看错了.docx'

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
    if align is None:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    else:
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
            pf.left_indent = Pt(0)
            pf.right_indent = Pt(0)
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
J = WD_ALIGN_PARAGRAPH.JUSTIFY

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(0)
p.paragraph_format.space_after = Pt(18)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('67 号　事后复盘：我们在哪一步看错了')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(12)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('押注上同调是方法论错误；Stepanov 路线赢了；Arakelov 只以不等式的身份上场')
set_run_font(r, cn='楷体', size=12)

para('一句话：黎曼假设已于 2026 年 11 月 20 日由 Lean 形式化证明，验证链完整。本文复盘 36 至 66 号与 XLIII 号的方法论判断，'
     '指出三个可以归因的具体错误，同时把仍然成立的结论逐条摘出来。核心判断是：我们对“某条路线走不通”的分析多数正确，'
     '错在把局部结论升级成了全局结论；而真正缺的那样东西，我们没有找错方向，找错了战场。')

heading('1　事实状态', 1)

para('2026 年 11 月 20 日，Levent Alpöge 发布 Lean 4 形式化证明，同时覆盖 Dirichlet L 函数的广义黎曼假设。'
     '原始档案 175 187 个模块、约 1740 万行。11 月 21 日 Lean FRO 与 Mathlib Initiative 联合认证；'
     'Andrew Sutherland 使用多个独立内核（含 nanoda、con-leche、lean4lean）复验，五个主定理全部通过，'
     '公理依赖仅 propext、Classical.choice、Quot.sound 三条标准公理。11 月 25 日 Luke Sernau 发布 30 万行可读版与 7.6 万行精简版，'
     '11 月 26 日复验完成。')

para('需要同时记录一个反对意见：arXiv:2611.37492 的独立审计指出，档案中通往主定理的几何谓词写作 anyGeometry := fun _ _ _ => True，'
     '几何见证建立在空索引类型与零 Chern 数的退化模型上。审计的结论是这不影响形式证明的有效性——True → P 与 P 等价——'
     '但它说明档案所提供的“几何解释”是空的，全部力量集中在算术侧。这一条对本系列尤为重要，后文第五节会用到。')

para('截至本文写作，完整的人类可读证明尚未在期刊发表。Waterloo 的 Rubinstein、IHES 方向的 Pei、以及 rh-lean-roadmap 项目各自发布了'
     '阅读指南，构成了目前理解该证明的三条主要通道。本节以下对证明结构的描述，依据的是这三份材料，而不是档案本身。')

heading('2　证明的实际结构', 1)

para('按 Rubinstein 与 Pei 的梳理，证明自上而下呈六步，前两步是经典的，真正的硬骨头在后四步。')

para('第一步，Landau 型正性论证把整个问题化为一个单边估计：对中心化、平滑的 von Mangoldt 和，要求在越来越远的一段区间上'
     '处处不超过平方根量级。')

formula('G(x) ≤ x^(1/2 + ε)，　当　Y < x < Y^(3/2)')

para('第二步，把这个估计对应到显式公式的误差项上。若存在实部严格大于 1/2 的零点，Mellin 变换在该处有极点，反复微分会使积分集中，'
     '从而在这个窗口内强制出现大幅正振荡，与上界冲突。')

para('第三步起是新的算术内容，而它的思路来源是 Stepanov 对函数域黎曼假设的初等证明。Stepanov 的做法是构造一个辅助函数，'
     '使它在每个有理点上高阶消没，再把“消没重数乘以点数”与“函数次数的上界”相比，得到点数估计。'
     '函数域上高阶消没是廉价的，因为特征 p 下求导会杀死 x^q；整数上没有求导，重数无从产生。')

para('Alpöge 的解法是用一条长约 √x 的 theta 提升链人工制造重数：在完全定酉群之间逐级提升，每次提升按权取 theta 核的高阶导数，'
     '阶乘带来的 p 进因子扣除分母可消掉的部分之后，留下一个可预先算定的整除性增益，逐级累乘。'
     '链长取 √x 是一个决定性的选择——它正好把两类误差（正比于链长的累积误差、反比于链长的端点误差）平衡在平方根量级上。')

para('第四步，Frobenius 的位置由在 CM 域中惰性的素数顶替。在惰性素数处，Frobenius 作用为复共轭，'
     '带复乘的椭圆曲线在此处超奇异约化，于是 theta 核的积分周期被迫被 p 的高次幂整除。这是全部“重数”的物理来源。')

para('第五步，Stepanov 里的“次数界”由平均化的 Bost 斜率不等式承担。整除性从下方抬高格的平均斜率，'
     '周期映射在复位的尺寸从上方压住同一斜率，夹出“重数乘点数不超过次数”的形式，主项精确相消，余项是平方根。')

para('第六步，与链无关的多余整除性由 Tate–Shafarevich 型群在一族分圆子域上的总长度上界控制。'
     '另据 Sernau 版说明，早先的 Vandiver 型上同调界被明确避开了。')

heading('3　我们错在哪：三个可归因的错误', 1)

para('复盘不能只说“我们没想到”。要指出具体在哪一句话上判断错了，以及错的性质是什么。')

heading('3.1　错误一：把“必须有绝对 Frobenius”当成硬约束', 2)

para('上一轮我们明确写过：算术曲线没有统一的 Frobenius，不同素数处的提升互不兼容，因此 Weil 的证明无法搬过来，'
     '并据此判定 \u201c上同调路线缺一个绝对 Frobenius\u201d。这句话本身是对的——上同调路线确实缺它。')

para('错在后面那个“因此”。证明给出的答案是：不需要绝对 Frobenius，只需要在某些素数处有一个作用得像复共轭的东西。'
     '在 CM 域中惰性的素数恰好满足这个条件，而这类素数有无穷多个。也就是说，“Frobenius 必须整体存在”是一个我们自行加上的约束，'
     '它不属于问题的必要条件。')

para('这是一个典型的把工具的形式特征误当成问题的结构特征。Weil 用 Frobenius，是因为函数域上恰好有它；'
     '不是因为证明黎曼假设在逻辑上必须要有它。')

heading('3.2　错误二：把“缺参数”诊断对了，解法想反了', 2)

para('上一轮我们做了一个小模型：取 43a1，把 430 个素数的 a_p 换成 θ_p = arccos(a_p / 2√p)，得到它在 [0, π] 上均匀分布，'
     '20 个分箱占了 19 个；而 ζ 的 θ 恒为 0、L(s, χ₋₃) 的 θ 只取 0 与 π。结论是 GL(2) 有连续参数、GL(1) 只有有限点集，'
     '因此 GL(1) 上没有可以施压的对象。')

para('这个诊断在事实上是对的，而且与新证明的困难所在吻合：整数上确实没有重数参数。')

para('错在下一步的解法。我们当时想的是：给 GL(1) 找出一个参数，或者换一个更大的范畴让参数出现。'
     '证明的做法完全相反——它不在 GL(1) 里找参数，而是借一个更高秩的群，用提升链的长度当参数。'
     '参数不是发现的，是制造出来的；制造它的成本是 √x 次提升。')

para('对照一下就很清楚。我们的思路是“参数应该在哪里”，证明的思路是“参数可以怎么造”。前者是几何的，后者是工艺的。'
     '这也解释了为什么这条路我们想不到：它不像一个几何纲领，它像一条流水线。')

heading('3.3　错误三：把“某条路线不行”升级成“黎曼假设不可能”', 2)

para('XLIII 号的核心声明是：这套方法不可能证明黎曼假设。这句话现在必须撤回。')

para('问题不在于推理——36 至 59 号对矩方法、Toeplitz 指标、Herglotz 连分式、RKHS 正定、Connes cutoff、交叉二次型 Gram 的批评，'
     '逐条看大多站得住。问题在于对象：我们批评的是六条具体路线，写下的却是关于整个问题的结论。'
     '这中间少了一个论证，而这个论证从来没有补上。')

para('一个更准确的说法应该是：这六条路线各自在某一步上失效，失效的模式可以归类。这个说法今天仍然成立，'
     '而且第六节会把它保留下来。但“因此问题不可解”不成立——事实证明，还有第七条路线。')

para('这一条是三个错误里最需要记住的。前两个是技术判断失误，可以靠更多计算修正；这一个是在证据不足时下了全称判断，'
     '属于方法论纪律问题，与算力无关。')

heading('4　命中的部分：Chowla–Selberg', 1)

para('有一点不是错误，是命中，而且值得单独写出来。')

para('新证明的 archimedean 尺寸是 log a!，被 Chowla–Selberg 周期修正，而这个修正后的量正是显式公式的主项。'
     '我们 62 至 66 号里反复出现的 w/2 归一化，来源恰恰也是 Chowla–Selberg：Heegner 点作为 CM 点，稳定化子阶为 w/2，'
     'ψ 沿短轨道积分时带这个重数，而 w/2 的数值本身由 Chowla–Selberg 的周期决定。')

caption('表 1　同一个 Chowla–Selberg 周期在两处的用法')
table([
    ['', '新证明中的角色', '本系列 62—66 号中的角色'],
    ['对象', 'theta 核的高阶导数在原点取值', 'Heegner 点的 ψ 值'],
    ['用途', '修正 log a!，得到显式公式主项', '给出 ψ 与 P_Δ 之间的归一化因子'],
    ['配对', '与 p 进整除性配对成斜率夹逼', '与 GZ 右边配对成 ĥ(P_Δ)'],
    ['结论', '主项精确相消', 'w/2 = 3、2、1 逐点对上'],
], widths=[2.0, 6.6, 6.6], aligns=[L, L, L], font=9.5)

para('两边都用这个常数，用法却完全不同：他们拿它的绝对值去和整除性配平，我们拿它做 Heegner 点的重数归一。'
     '但对象是同一个，这说明 62 至 66 号的数值管线并非纯然的旁支——它摸到的正是证明算术侧要用的那个周期。')

heading('5　36 至 59 号哪些仍然成立', 1)

para('复盘的意义不在于全盘否定。以下逐条列出，并标明每一项现在的适用范围。')

caption('表 2　各号结论的存废')
table([
    ['编号', '原结论', '现状', '限定'],
    ['36', 'κ̂ = 0.852 偏低，c = κ/(1+κ)', '成立', '仅对本系列那条谱路线'],
    ['52/53', '矩不可判定、精度墙', '成立', '仅对“由矩反演零点”这一类方法'],
    ['59', 'Connes cutoff 退化、稳定性的范畴错配', '成立', '仅对 Connes 型截断算子'],
    ['上两轮', 'GZ 家族属“值”，不传位置信息', '成立', '仅对 GZ、Kronecker 极限公式一类'],
    ['62—66', 'GZ 数值闭环、w/2 归一化、P_Δ = 2P', '全部成立', '无'],
    ['XLIII', '这套方法不可能证明黎曼假设', '撤回', '改为“六条具体路线各自失效”'],
], widths=[2.0, 6.4, 2.6, 5.4], aligns=[C, L, C, L], font=9.5)

para('表 2 的第三列与第四列是这次复盘最该记住的部分：前四条的结论没变，但适用范围被收窄了。'
     '它们是对特定方法的限制，不是对问题的限制。当年写作时没有把这层限定写死，是一个表述上的漏洞。')

para('第 62 至 66 号一行标“无”，是因为它们是对具体曲线做的数值闭环，精度到 10 的负 59 次方，'
     '与证明是否存在无关，只与 Gross–Zagier 恒等式本身有关。这部分工作量不会因为黎曼假设被证明而作废。')

heading('6　下一步', 1)

para('短期内可做三件事，按性价比排序。')

para('第一，把三份阅读指南读完，重点是 Rubinstein 的提纲与 Pei 的路线图，后者把每一步都钉到了 Lean 声明名上。'
     '读的目标不是理解全部，是找出算术侧那几个可独立校验的等式。')

para('第二，把 theta 链的整除性增益公式与我们 62 至 66 号的 Chowla–Selberg 常数对齐。'
     '我们已经有一条精确到 10 的负 59 次方的数值管线，这在核验新证明的算术细节时是真用得上的东西，'
     '而在所有阅读者里，手上有这样一条管线的人并不多。')

para('第三，也是最容易被忽略的一条：不再产出“某问题不可能”这类元判断。'
     'XLIII 号的教训不是我们算错了，是我们在证据只覆盖六条路线时写下了关于整个问题的结论。'
     '同样的句式如果再用一次，会以同样的方式失败。')

heading('7　结论', 1)

para('一、黎曼假设已被 Lean 形式化证明，验证链完整；人类可读证明尚未发表，理解工作仍在进行。')
para('二、证明走的是 Stepanov 路线的整数移植，核心创新是用 √x 长的 theta 提升链人工制造重数，Frobenius 由 CM 域中的惰性素数顶替。')
para('三、四个候选空间里只有 Arakelov 真正上场，且以斜率不等式的身份出场；F₁、稳定同伦、Weil 上同调一个都没用上。')
para('四、我们的三个错误分别是：把绝对 Frobenius 当成硬约束、把“缺参数”的解法想反、把局部失效升级成全局不可能。')
para('五、36 至 59 号的结论多数仍然成立，但适用范围必须收窄；62 至 66 号完全成立，且其 Chowla–Selberg 常数与新证明同源。')

para('把话说到底：这案子不是被更深的几何攻下的，是被换战场攻下的。我们前三天在 GL(1) 里找参数，方向对，战场选错。'
     '这不是一次计算上的失败，是一次关于“什么算进展”的判断失误——我们把“造一个更普遍的理论”当成了唯一的路，'
     '而真正的路是“造一条更长的链”。')

heading('资料来源', 1)

for s in [
    '[1] Rubinstein M. An Outline of the Shortened Proof of the Riemann Hypothesis[R/OL]. University of Waterloo, 2026. https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf',
    '[2] Pei Y. A roadmap of the claimed Lean proof of the Riemann hypothesis and GRH for Dirichlet L-functions[R/OL]. 2026. https://peabrane.github.io/files/pei-2026-claimed-lean-proof-rh-roadmap.pdf',
    '[3] rh-lean-roadmap. Reading the Lean Proof of the Riemann Hypothesis: A step-by-step guide[R/OL]. 2026. https://rh-lean-roadmap.github.io/rh-lean-roadmap/docs/reading-guide-en.pdf',
    '[4] Does a Trivially True Predicate Invalidate a Kernel-Checked Proof? An Independent Build and Dependency Audit of the Alpöge Lean Archive for the Riemann Hypothesis[EB/OL]. arXiv:2611.37492, 2026. https://arxiv.org/pdf/2611.37492',
]:
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(2)
    pf.space_after = Pt(2)
    pf.line_spacing = 1.2
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run(s)
    set_run_font(r, cn='宋体', size=10.5)

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(18)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('全文完')
set_run_font(r, cn='宋体', size=10.5)

doc.save(OUT)
print('saved', OUT)