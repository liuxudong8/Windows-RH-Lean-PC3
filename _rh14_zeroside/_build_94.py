# -*- coding: utf-8 -*-
"""89 号构建：ε₂ 不是那个变量"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\94_那句话.docx'

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.top_margin = sec.bottom_margin = Cm(2.5)
sec.left_margin = sec.right_margin = Cm(2.5)


def set_run_font(run, name='宋体', size=12, bold=False, color=None):
    run.font.name = name
    run.font.size = Pt(size)
    run.bold = bold
    rPr = run._element.get_or_add_rPr()
    rf = rPr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); rPr.append(rf)
    rf.set(qn('w:eastAsia'), name)
    rf.set(qn('w:ascii'), 'Times New Roman' if name == '宋体' else name)
    rf.set(qn('w:hAnsi'), 'Times New Roman' if name == '宋体' else name)
    if color: run.font.color.rgb = color


def para(text, indent=True, size=12, bold=False, align=None, after=6, line=1.5, name='宋体'):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(0); pf.space_after = Pt(after)
    pf.line_spacing = line
    if indent: pf.first_line_indent = Pt(size * 2)
    if align is not None: p.alignment = align
    parts = text.split('**')
    for i, seg in enumerate(parts):
        if not seg: continue
        r = p.add_run(seg)
        set_run_font(r, name, size, bold or (i % 2 == 1))
    return p


def heading(text, level=1):
    sizes = {1: 16, 2: 13.5, 3: 12}
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(16 if level == 1 else 10)
    pf.space_after = Pt(8 if level == 1 else 5)
    pf.line_spacing = 1.3
    pf.keep_with_next = True
    r = p.add_run(text)
    set_run_font(r, '黑体', sizes[level], True)
    return p


def formula(text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(4); pf.space_after = Pt(6)
    pf.line_spacing = 1.4
    pf.left_indent = Cm(0.8)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    set_run_font(r, '宋体', 11.5, False)
    return p


def caption(text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(8); pf.space_after = Pt(3)
    pf.line_spacing = 1.2
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(text)
    set_run_font(r, '黑体', 10, True)
    return p


def shade(cell, hexcolor='EFEFEF'):
    tcPr = cell._tc.get_or_add_tcPr()
    el = OxmlElement('w:shd')
    el.set(qn('w:val'), 'clear'); el.set(qn('w:color'), 'auto'); el.set(qn('w:fill'), hexcolor)
    tcPr.append(el)


def table(header, rows, widths=None, fs=9.5, align=None):
    t = doc.add_table(rows=1, cols=len(header))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t.rows[0]
    trPr = hdr._tr.get_or_add_trPr()
    th = OxmlElement('w:tblHeader'); th.set(qn('w:val'), 'true'); trPr.append(th)
    for i, h in enumerate(header):
        c = hdr.cells[i]
        c.text = ''
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2); p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.05
        r = p.add_run(h); set_run_font(r, '黑体', fs, True)
        shade(c)
    for row in rows:
        cells = t.add_row().cells
        trPr2 = t.rows[-1]._tr.get_or_add_trPr()
        cs = OxmlElement('w:cantSplit'); cs.set(qn('w:val'), 'true'); trPr2.append(cs)
        for i, v in enumerate(row):
            c = cells[i]
            c.text = ''
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if (align is None or align[i] == 'c') else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1.5); p.paragraph_format.space_after = Pt(1.5)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(str(v)); set_run_font(r, '宋体', fs, False)
    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0); sp.paragraph_format.space_after = Pt(0)
    sp.paragraph_format.line_spacing = 1.0
    r = sp.add_run(''); set_run_font(r, '宋体', 6)
    return t





p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(2)
r = p.add_run('94 号：那句话')
set_run_font(r, '黑体', 18, True)
p2 = doc.add_paragraph()
p2.paragraph_format.space_after = Pt(14)
r = p2.add_run('给定解析秩，Sha 的压制是总量级的——两曲线、带界、三个具名反例条件')
set_run_font(r, '宋体', 11.5, False, RGBColor(0x55, 0x55, 0x55))

heading('一、陈述', 1)
para('设 E 是定义在 Q 上的椭圆曲线，d 取遍基本判别式 d < 0 中满足扭曲后根号 +1 的那些（'
     'E 秩 1 时取 χ_d(N) = +1，E 秩 0 时取 χ_d(N) = −1），记 r(E^d) 为 E^d 的解析秩，'
     'Sha(E^d) 为 Tate–Shafarevich 群。定义**条件非平凡率**')
formula('p_r(E) = #{ d : Sha(E^d) ≠ 1 且 r(E^d) = r } / #{ d : r(E^d) = r }')
para('本次实测给出：')
formula('p_0 = 67.06%    （6113 / 9116 行，四条曲线，95%CI [66.09%, 68.02%]）')
formula('p_2 = 0.216%    （2 / 926 行，两条曲线，95%CI [0.059%, 0.784%]）')
para('两者相差 **310 倍**。若真实的 p_2 与 p_0 同量级（取 30%），926 行里只出现 2 例的概率是 3.6E−144。')
para('这句话的强度不在于"秩 2 层 Sha 平凡"，那是 90 号就写过的、而且能被恒等式消化的；'
     '强度在于：**压制作用在 Sha 的整个阶上，不只是 2-部**。'
     '2-部与 3-部在秩 0 层同样常见（24.7% 与 26.4%），而秩 2 层两样都没有。')

heading('二、定义与口径（可复核）', 1)
para('**秩的分层方式**：秩 0 行取 L(1) ≠ 0；秩 2 行取 L(1) = 0（数值上 |L(1)| < 1E−20）且消没阶恰为 2。'
     '933 行逐行 lfunorderzero 均为 2，无一行是 4 阶，所以本族不存在秩 ≥ 4 层。'
     '秩 1 与秩 3 被 w = +1 与"奇秩则零点奇重"共同排除。')
para('**总 Sha 的两种量法**：秩 0 层用 BSD 首项 #Sha = L(1)·|tors|²/(Ω·tam)，取 m = round(√#Sha)；'
     '秩 2 层用 #Sha = L\'\'(1)·|tors|²/(2·Ω·Reg·tam)，Reg 由 ellrank 给出的两个生成元作高度阵取行列式。'
     '三曲线与 67a1 的扭曲线 tors 全为 1，所以 |tors|² 因子实际不参与。')
para('**2-部的量法**：nCv = #ell2cover(E^d) = dim Sel₂。秩 0 行 dim Sha[2] = nCv；秩 2 行 dim Sha[2] = nCv − 2。'
     '这条恒等式只对 2-部成立，对总阶没有任何约束——这正是下面第三节的前提。')
para('**解码的可解条件**：秩 2 的 #Sha 需要两个独立生成元。ellrank 返回 [r, s, 0, pts]，点在第四分量；'
     '只有 #pts = r = 2 才可解，否则 matdet 给出的是 h(P₁) 本身而非 Reg。'
     '37a1 满足条件 786/933 = 84.3%，67a1 满足 140/166 = 84.3%（两条曲线同一比例，属巧合）。')

heading('三、证据', 1)
caption('表 1　秩 0 层的总 Sha 非平凡率（四曲线）')
table(['基曲线', 'a-不变量', 'N', '行数', '#Sha > 1', 'p_0', '95% CI'],
      [['37a1', '[0,0,1,−1,0]', '37', '5317', '3616', '68.01%', '[66.74, 69.25]'],
       ['43a1', '[0,1,1,0,0]', '43', '1317', '887', '67.35%', '[64.77, 69.83]'],
       ['89a1', '[1,−2,0,0,1]', '89', '1328', '873', '65.74%', '[63.14, 68.24]'],
       ['67a1', '[0,1,1,−12,−21]', '67', '1154', '737', '63.86%', '[61.05, 66.59]'],
       ['合计', '—', '—', '9116', '6113', '67.06%', '[66.09, 68.02]']],
      widths=[2.2, 4, 1.4, 1.8, 1.8, 2.2, 3.4], align=['c', 'l', 'c', 'c', 'c', 'c', 'c'])
para('四曲线的水平略有漂移，极差 4.2 个百分点，全部落在彼此的置信区间边缘之外但同一量级：'
     '67a1 与 37a1 的差（4.15 点）z ≈ 2.7。所以**"三分之二"这个量级是稳的，"精确 26.5%"那种说法不是**——'
     '后者只是 2-部，且逐曲线漂得更厉害（24.7 到 30.8）。')
caption('表 2　秩 2 层的总 Sha 非平凡率（两曲线）')
table(['基曲线', '可解行数', '不可解', '#Sha = 1', '#Sha > 1', 'p_2', '95% CI'],
      [['37a1', '786', '147', '784', '2', '0.254%', '[0.070, 0.923]'],
       ['67a1', '140', '26', '140', '0', '0.000%', '[0.000, 2.671]'],
       ['合计', '926', '173', '924', '2', '0.216%', '[0.059, 0.784]']],
      widths=[2.2, 2.4, 2.0, 2.2, 2.2, 2.2, 3.6], align=['c', 'c', 'c', 'c', 'c', 'c', 'c'])
para('两条曲线在秩 2 层给出的数分别是 2/786 与 0/140，一个 0.25%、一个 0——它们不是"都在 1% 以下"，'
     '而是**都在零附近**，且 67a1 的 140 行里 #Sha 全是精确 1（含一行给 1/9 的 k = 3 子格，仍为 1）。'
     '残差量级 1E−50 以上，不是"接近整数"。')
caption('表 3　两个秩层里的 2-部与 3-部（秩 0 层，按 √#Sha 分解）')
table(['基曲线', '总非平凡', '2-部（nCv 可见）', '3-部（nCv 不可见）'],
      [['37a1', '68.01%', '24.71%', '26.35%'],
       ['43a1', '67.35%', '29.16%', '25.36%'],
       ['89a1', '65.74%', '30.80%', '24.77%'],
       ['67a1', '63.86%', '29.46%', '26.00%']],
      widths=[3, 4, 4.5, 4.5], align=['c', 'c', 'c', 'c'])
para('表 3 是这句话的支点。2-部只占总量级的三分之一强，3-部与之相当。'
     '所以"秩 2 层 Sha[2] = 0"这种说法，即便成立，也只关掉三分之一；'
     '真正被测到的是"秩 2 层的总 Sha 也几乎全为 1"，这需要 3-部一起消失，而实测确实消失了。')

heading('四、为什么这个差不能被恒等式吃掉', 1)
para('第一层辩护：nCv = rank + dim Sha[2] 只约束 2-部。它说的是"秩 2 行至少要占掉两维 Selmer"，'
     '对 Sha 的 3-部、5-部、以及总阶，一个字都不说。表 3 里秩 0 层的 3-部有 24–26%，'
     '若压制只作用在 2-部，秩 2 层的 926 行里应出现约 230 例 3-部非平凡，实测 2 例。')
para('第二层辩护（也是更硬的一层）：连"2-部被秩吃掉"这个预算式解释都不成立。'
     '若 dim Sel₂ 在族内大致恒定，那秩 2 行把预算占满、Sha[2] 无处生长，是个自然解释。'
     '但实测秩 0 层的平均 dim Sel₂ 只有 0.529（= 2 × 0.2646），秩 2 层是 2.00。'
     '**预算没有被吃紧，反而翻了三倍。** 所以那 310 倍不是"空间不够"，是"Sha 在这些行上就是不出现"。')
para('第三层：这个差不是采样偏。秩 2 的可解子样本 |Δ| 中位数小于全体（8477 对 12115），'
     '但按 |Δ| 十分位分层后，秩 0 层的密度在各档都是 20–30% 的平线（19.95 / 25.63 / 28.27 / 30.15 / '
     '29.23 / 24.62 / 26.51 / 27.76 / 27.64 / 24.87），秩 2 层在每一档都是 0——包括 |Δ| 最小的那一档（0/94）。'
     '换基曲线（67a1，三段不重叠窗口各 440 行）得到同一图景：秩 0 层 26.96 / 28.53 / 32.90，秩 2 层 0/58、0/51、0/57。')

heading('五、三个具名反例条件', 1)
para('这一节是这份文件里最有用的部分。以下三件事任意一件成立，上面那句话就死，而且各自死法不同。')
caption('表 4　反例条件、触发阈值、检验成本')
table(['编号', '反例内容', '触发阈值', '成本', '死法'],
      [['F1', '第三条曲线的秩 2 层', 'n ≥ 200 时非平凡 ≥ 10 例（≥ 5%）', '约半天', '降为曲线个性'],
       ['F2', '非扭曲族（按 conductor 分层）', 'p_2 ≥ 20%（与 p_0 同量级）', '高', '降为扭曲族结构'],
       ['F3', '秩 2 层单独测 3-部', 'Sha[3] 非平凡 ≥ 20%', '中', '总量级垮，只剩 2-部']],
      widths=[1.4, 6, 7, 2.2, 4.6], align=['c', 'l', 'l', 'c', 'l'])
para('**F1 的具体形式**：取第三条基曲线（37a1、67a1 之外的，比如 61a4、71a1、79a1），'
     '在同一 |Δ| 网格上枚举、定位解析秩 2 行、跑生成元与秩 2 解码。'
     '若 200 行里出现 10 例以上非平凡，那"秩 2 层 Sha 平凡"就只是这两条曲线的运气。'
     '这是最便宜的一条，也是优先级最高的一条——两条曲线远不够，三条才勉强，四条才算稳。')
para('**F2 的具体形式**：离开二次扭曲族。按 conductor 分层（比如 N ≤ 5000 的全部曲线），'
     '用 2-部做筛（ell2cover 全量很便宜，5 毫秒一行），先看"秩 2 与 Sha 偶的关系"是否也在非扭曲族里消失。'
     '若在非扭曲族里 p_2 与 p_0 同量级，那本研究测到的全部现象就是"二次扭曲如何产生高秩"的副产品，'
     '与 Sha 的一般性质无关。这是最致命的一条，也是为什么这句话只能写在"二次扭曲族"这个前提下。')
para('**F3 的具体形式**：用 3-下降或 3-Selmer 在秩 2 层单独测 3-部。'
     '本文的 3-部是从"总 #Sha 是整平方、m = round(√#Sha)"里反推的，'
     '虽然精确到 1E−50，但它的可信度依赖于 Ω、Reg、tam 三个量的口径都对。'
     '若 3-下降独立给出"秩 2 层 3-部非平凡占 20%"，那本文的 0.216% 就说明解码系统性地把 #Sha 算成了 1，'
     '整个第二节的口径要推倒重来。')

heading('六、边界（必须一起引用的部分）', 1)
para('1. **全部是数值，无证明。** 本文件没有一条定理，只有带置信区间的频率。')
para('2. **族是二次扭曲族。** 固定基曲线、d < 0 变化。这是本族，不是全体椭圆曲线。F2 没做之前，'
     '这句话的适用范围不能扩大。')
para('3. **|Δ| ≤ 4×10⁴。** 37a1 到 39988，67a1 采样到 38963，43a1 与 89a1 到 1×10⁴。更大的 |Δ| 未测。')
para('4. **覆盖率 84.3%。** 秩 2 层有 173 行因生成元不齐或秩未证而不可解，它们没有进入 p_2 的分母。'
     '这是一个已知的选择效应，方向上无法判断（缺生成元的行 |Δ| 更大，若 Sha 随 |Δ| 变富，p_2 会被低估）。')
para('5. **67a1 只有 140 行。** 它的上界 2.671% 明显高于 37a1 的 0.923%，这是样本量的差，不是曲线的差。')
para('6. **p_0 的精确值不可跨曲线搬运。** 63.86% 到 68.01% 的漂移是真的（z ≈ 2.7），'
     '所以"三分之二"能用，"67%"不能用；"四分之一"（2-部）更不能用。')

heading('七、一句话版本与买家验收标准', 1)
para('**一句话**：对二次扭曲族，Sha 的非平凡率在解析秩 0 时约三分之二（67.06%），'
     '在解析秩 2 时约五百分之一（0.216%），差 310 倍；这个差同时出现在 2-部（24.7% 对 0.1%）'
     '与 3-部（26.4% 对 0%）上，因此不能用 nCv = rank + dim Sha[2] 解释。')
para('**给未来的模型（买家）的验收清单**。任何想解释"Sha 与秩如何耦合"的模型，必须同时对上四个数：')
para('(a) p_0 ≈ 0.67，且四曲线之间漂移不超过 5 个百分点；')
para('(b) p_2 ≈ 0.002，且两条曲线上都 ≤ 0.3%；')
para('(c) 秩 0 层的 2-部 ≈ 0.25、3-部 ≈ 0.26，两者同量级；')
para('(d) 平均 dim Sel₂：秩 0 层 0.53、秩 2 层 2.00。')
para('任何模型只要对上 (a)(b) 而对不上 (c)，说明它只解释了 2-部；对上 (a)(c) 而对不上 (b)，'
     '说明它没有秩的耦合机制；四项全对上，才轮到本文件退场。')
para('这四项里，(d) 是恒等式给的，不算模型的功劳；(a)(b)(c) 三项才是这张表真正的价值。'
     '换句话说：**这张表的用处不是证明什么，是让任何一个新模型必须在四个数上同时站住。**')

doc.save(OUT)
print('saved', OUT)
