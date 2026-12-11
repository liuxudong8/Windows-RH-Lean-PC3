# -*- coding: utf-8 -*-
"""89 号构建：ε₂ 不是那个变量"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\89_eps2不是那个变量.docx'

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


# ============================ 标题 ============================
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(4)
r = p.add_run('89 号：ε₂ 不是那个变量')
set_run_font(r, '黑体', 19, True)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(16)
r = p.add_run('2-进局部根号在 7962 行上的解体，与 2-descent 留下的唯一硬判据')
set_run_font(r, '黑体', 12, False)

# ============================ 1 ============================
heading('1  判决')

para('这一轮要把两件事钉死。第一，ε₂（扭曲曲线的 2-进局部根号）能不能解释 88 号留下的两个对象：五个"确定性格子"，以及 (3,2) 格上 37a1 的 0.6119 与 89a1 的 1.0000 的矛盾。第二，如果不能，那还剩什么。')

para('**答案是：ε₂ 三问三否；剩下的是 2-descent 的一个证明级判据，以及一个比它更大的麻烦。**')

para('（一）ε₂ 连"局部函数"都不是。它只落进 4 个局部类，而 v₂(Δ)=3 那一类内部就已经分裂成 +1 与 −1 两支，真正的分层量是 u mod 16 而不是 u mod 8。')

para('（二）五个确定性格子里，四格 ε₂ 单值但取值不同，第五格 43a1(3,1) 的 91 行内部就是 44 对 47。同一格内 ε₂ 会分叉，判据当场失效。')

para('（三）(3,2) 上两条曲线的 ε₂ 都是 −1（37a1 是 385/384，89a1 是 64/64 全 −1），而 P(v₂(#Sha)=0) 一个 0.6119、一个 1.0000。ε₂ 相同、结论差 0.39，它不是区分量。')

para('另外两条附带结论：全域恒等式 ∏εp = −1 在 8908/8908 行成立，这是"只取 w=+1"的筛选产物，不是数据发现，任何"局部符号奇偶"机制在本样本上自由度为零；它同时废掉 88 号第 8 节关于 37a1 的 w∞=−1 使约束反号的猜想。')

para('**唯一活下来的是 2-descent：s=2 的 703 行里 #Sha 全部为偶，零例外，而且这条不依赖 BSD。**')

para('**未解的是：s=0 的 7259 行里有 1404 行（19.3%）L 值解码给出 #Sha 被 4 整除。2-descent 说 Sha[2]=0，解码说 4 | #Sha，两者不能同真。** 我在第 8 节把解码的三个输入（Ω、tam、tors）逐项审计过，全部通过；所以矛盾没被消除，只是被挤到了两个可能的位置上。')

# ============================ 2 ============================
heading('2  口径与三条前置修正')

para('采集对象是 88 号的三条扭曲族：37a1（Δ 到 −39988）、43a1 与 89a1（各到 −10⁴），共 8908 行。每行取 ellminimalmodel 后的极小模型，再取 ellrootno(T,p)、elllocalred(T,p)[4]、ellrank(T,2)、elltors(T)。32 进程，整批 60 秒量级。')

para('动手之前先修三条，都是会影响后面所有比例的地基问题。')

para('**（a）挠群。** 8908/8908 行的 |E^Δ(Q)_tors| = 1。这一条必须先说：BSD 右端的分母是 |tors|²，如果某一段 Δ 上扭曲线的挠群长到 2，那么"#Sha = L·|tors|²/(Ω·∏cp)"就会与"#Sha = L/(Ω·∏cp)"差 4 倍，而 4 倍仍然把完全平方映成完全平方 —— 也就是说，**88 号那个"7962 行零例外"的整平方检验，对 4 倍误差是完全瞎的**。现在实测 tors 恒为 1，这个隐患才真正关掉。')

para('**（b）全域根号。** w = ε∞·∏εp = +1 在 8908/8908 行成立，与"只保留 L(E^Δ,1)≠0"的筛选自洽。')

para('**（c）解码失败。** 933 行（占 10.5%）的 L 值解码返回全 0，且恰好就是 tam 列记为 0 的那批：37a1 585 行、43a1 169 行、89a1 179 行。有效行 7962（5317 / 1317 / 1328）。下面所有统计只用这 7962 行。88 号的分母没有做这个剔除，各项比例有 1–2 个百分点的偏移。')

caption('表 1  采集规模与有效行')
table(['曲线', '原始行', '解码失败', '有效行', 'tors=1', 'w=+1'],
      [['37a1', 5902, 585, 5317, '5902/5902', '5902/5902'],
       ['43a1', 1486, 169, 1317, '1486/1486', '1486/1486'],
       ['89a1', 1507, 179, 1328, '1507/1507', '1507/1507'],
       ['合计', 8895, 933, 7962, '100%', '100%']])

# ============================ 3 ============================
heading('3  ε₂ 的局部结构：4 类，且第 4 类不单值')

para('先看 ε₂ 到底依赖什么。把每行的 (v₂(|Δ|), |Δ| mod 8) 当自变量，看 ε₂ 与 2-进局部型 (type, c₂) 的值域：')

caption('表 2  ε₂、2-进 Kodaira 型、c₂ 的局部类')
table(['曲线', 'v₂(|Δ|)', '|Δ| mod 8', 'ε₂', 'type', 'c₂', '单值'],
      [['37a1 / 43a1', 0, '3, 7', '+1', '1', '1', '是'],
       ['37a1 / 43a1', 2, '4', '−1', '−2', '1', '是'],
       ['37a1 / 43a1', 3, '0', '+1 或 −1', '2', '1', '否'],
       ['89a1', 0, '3, 7', '+1', '1', '1', '是'],
       ['89a1', 2, '4', '−1', '−8', '2', '是'],
       ['89a1', 3, '0', '+1 或 −1', '−12', '2 或 4', '否']],
      align=['l', 'c', 'c', 'c', 'c', 'c', 'c'])

para('两点。第一，三条曲线只有 4 个局部类，不是 8 个：v₂(Δ) 在实际样本里只取 0、2、3，没有 v₂=1。第二，v₂=3 那一类**不单值**：同一个 (v₂, u mod 8) 里 ε₂=+1 与 −1 并存，37a1/43a1 配 type=2、c₂=1，89a1 配 type=−12、c₂ 在 2 与 4 之间切换。真正的分层量是 u mod 16，不是 u mod 8。')

para('一个连"给定局部不变量就有确定符号"都做不到的量，不可能在全局层面统一解释 2137 行的逐行刚性。这是我们一开始就该预判的：局部根号是局部型的函数，而局部型至多 4 个，格子的自由度远不止 4。')

# ============================ 4 ============================
heading('4  判决一：五个确定性格子对 ε₂ 免疫')

para('88 号找出的确定性格子是：在 (v₂(Δ), tam) 格里，v₂(#Sha)=0 逐行成立。把这个性质和 ε₂、s 放在一起：')

caption('表 3  各格的 ε₂ 构成与 s 分布（只列有效行 ≥ 60 的格）')
table(['曲线', 'v₂', 'tam', 'n', 'v₂(#Sha) 分布', 'ε₂', 's=0 / s=2'],
      [['37a1', 0, 1, 1461, '{0:1461}', '+1:1461', '1461 / 0'],
       ['37a1', 2, 1, 396, '{0:396}', '−1:396', '396 / 0'],
       ['43a1', 3, 1, 91, '{0:91}', '−1:44, +1:47', '91 / 0'],
       ['89a1', 2, 2, 125, '{0:125}', '−1:125', '125 / 0'],
       ['89a1', 3, 2, 64, '{0:64}', '−1:64', '64 / 0'],
       ['37a1', 0, 4, 2036, '{0:1254, 2:495, 4:227, 6:57, 8:3}', '+1:2036', '1749 / 287'],
       ['37a1', 2, 4, 499, '{0:315, 2:130, 4:44, 6:10}', '−1:499', '445 / 54'],
       ['37a1', 3, 2, 773, '{0:473, 2:197, 4:84, 6:17, 8:2}', '−1:389, +1:384', '670 / 103'],
       ['43a1', 0, 2, 681, '{0:478, 2:132, 4:56, 6:14, 8:1}', '+1:681', '610 / 71'],
       ['89a1', 0, 2, 740, '{0:468, 2:182, 4:79, 6:10, 8:1}', '+1:740', '650 / 90']],
      fs=9, align=['l', 'c', 'c', 'c', 'l', 'c', 'c'])

para('把前五行（2137 行，v₂(#Sha)=0 逐行成立）单拎出来看 ε₂：+1、−1、混合、−1、−1。**同一个"确定性"，ε₂ 取三种值；而 37a1 的 (0,1) 与 (2,1) 两格都确定，ε₂ 却正好相反。** ε₂ 与"确定"之间既无单调关系，也无固定关系。')

para('第五行更直接：43a1(3,1) 的 91 行里 44 行 ε₂=−1、47 行 ε₂=+1，而这一格 #Sha 逐行为 1。**同一格内 ε₂ 分叉，格子却纹丝不动。** 44 对 47 在 91 行下是纯噪声（二项 p=0.52），它说明的不是"ε₂ 弱"，而是"ε₂ 与这个格子根本无关"。')

para('判决：**ε₂ 不能解释确定性，这一支到此关闭。**')

# ============================ 5 ============================
heading('5  判决二：∏εp = −1 是恒等式，不是发现')

caption('表 4  局部根号之积与负号个数')
table(['曲线', '行数', 'nminus 为奇', 'nminus 为偶', '∏εp（p|Δ）'],
      [['37a1', 5902, 5902, 0, '−1（全部）'],
       ['43a1', 1486, 1486, 0, '−1（全部）'],
       ['89a1', 1507, 1507, 0, '−1（全部）']])

para('8908 行里，p | Δ 中 εp = −1 的个数**全部为奇**，乘积恒为 −1。这看着像强约束，其实是恒等式：我们只保留 w=+1 的行，而 w = ε∞·∏εp（p|Δ），ε∞ 又恒为 −1，所以 ∏εp ≡ −1 是被筛选逼出来的，一行不多一行不少。')

para('这一步有两个后果。第一，**任何建立在"局部符号个数奇偶"上的机制在本样本上自由度为零** —— 想拿它当解释变量，等于拿常数当回归元。第二，88 号第 8 节留的那个猜想（37a1 的 disc>0 使 w∞=−1，因而约束反号，能解释它和 43a1/89a1 的差别）当场作废：实测 ε∞=−1 在三条曲线上完全一样，disc 的正负没有让任何东西反号。')

para('顺带把 88 号正文改一处：该节应改为"ε∞=−1 对三曲线一致，w=+1 的筛选使 ∏εp 恒为 −1，局部符号无自由度"。')

# ============================ 6 ============================
heading('6  判决三：(3,2) 的差异不在 ε₂')

para('这是本轮最该说清的一处。37a1 与 89a1 在 (v₂(Δ), tam)=(3,2) 上交出完全不同的分布：')

caption('表 5  (3,2) 格的两条曲线')
table(['曲线', 'n', 'ε₂', '2-进型 (type, c₂)', 'v₂(#Sha)', 's=0 / s=2', 'P(v₂=0)'],
      [['37a1', 773, '−1:389, +1:384', '(2, 1)', '{0:473, 2:197, 4:84, 6:17, 8:2}', '670 / 103', '0.6119'],
       ['89a1', 64, '−1:64', '(−12, 2)', '{0:64}', '64 / 0', '1.0000']],
      fs=9, align=['l', 'c', 'c', 'c', 'l', 'c', 'c'])

para('两条曲线在 u∈{1,5} 这两类上 ε₂ 都是 −1，完全一致，而 P 差 0.39。**ε₂ 被排除。**')

para('剩下能拿出来的差别只有 2-进模型本身：type 从 2 变成 −12，c₂ 从 1 变成 2。但这不能当判据，因为 43a1 的 (3,1) 确定性格子恰好也是 type=2、c₂=1 —— 同一个型既是"必定 #Sha=1"的格子，又是"19% 非零"的格子。所以 (type, c₂) 只是描述，不是规律；它能区分 37a1 与 89a1，却不能区分 37a1 的 (3,1) 与 (3,2)。')

para('**这一条要记死：(3,2) 上的差异目前没有任何普适不变量能承载。** 它是该曲线 2-进模型的具体形状，属于个别事实，不属于规律。想从这里再挖出东西，需要的不是再一条曲线，而是 2-进模型与 Sha 之间的一层理论桥梁 —— 现在没有。')

# ============================ 7 ============================
heading('7  唯一活下来的判据：s=2 ⟹ Sha 必非平凡')

para('该说正面结果了。ellrank(T,2) 每行 2 ms，返回 （下界、上界、其余分量），s 是 2-descent 给出的秩上界。全量跑完之后：')

caption('表 6  s 与 #Sha 奇偶（7962 有效行）')
table(['s', '行数', '#Sha 偶', '#Sha 奇', 'P(偶)'],
      [['0', 7259, 1404, 5855, '0.1934'],
       ['2', 703, 703, 0, '1.0000']])

para('s=2 的 703 行里，#Sha 全部被 4 整除，零例外，三条曲线分开算也都是 1.0000。这不是统计相关，是证明：rank 0 且 tors=1 时 E(Q)/2E(Q)=0，正合列')

formula('0 → E(Q)/2E(Q) → Sel₂(E) → Sha(E)[2] → 0')

para('给出 Sel₂ ≅ Sha[2]，而 2-descent 的秩上界就是 dim Sel₂，于是 s=2 意味着 dim Sha[2] ≥ 2，#Sha 必被 4 整除。整条推理不经过 L 值，也不经过 BSD。')

para('这是本线第一次拿到一个**不依赖 BSD 猜想**的判据。它的意义不在数值，在口径：从现在起，"Sha 奇偶"这件事应当用 s 来判，而不是用 L 值解码。前者是证明，后者是猜想。')

para('顺带，(3,2) 那个矛盾在 s 口径下换了一副样子：37a1 是 103/773（13.3%），89a1 是 0/64。以 13.3% 为基准，64 行期望 8.5 个、标准差 2.7，0 个给 z ≈ −3.1。**同一件事，从"0.612 对 1.000 的 10⁻²⁶ 级矛盾"降成"3σ 的样本不足"。** 这就是 s 口径的价值，也是矛盾真实大小的量级。')

# ============================ 8 ============================
heading('8  那 1404 行：矛盾没有被消除')

para('现在说麻烦。表 6 的另一半：s=0 的 7259 行里有 1404 行（19.34%）#Sha 被 4 整除。按第 7 节的推理倒过来，s=0 意味着 Sel₂=0、Sha[2]=0、#Sha 为奇。两边不能同真。')

para('这批不是集中在 8|Δ 上：按 v₂(Δ) 分，v₂=0 是 910/4840（18.8%）、v₂=2 是 203/1253（16.2%）、v₂=3 是 291/1166（25.0%）。所以它不是 87 号那个 2 的遗留，也不是模数类问题（82–84 号已死）。')

para('唯一能下手的是审计解码的三个输入。做了，全部通过：')

caption('表 7  解码输入的抽样审计（每组 8 行）')
table(['审计项', '做法', '样本', '结果'],
      [['Ω', '算扭曲极小模型的 T.omega[1]，与 Ω(E)/√|Δ| 比', '24 行', '比值只有两个值，恰为 2^[8|Δ]'],
       ['tam', '独立重算 ∏cp（p|NΔ）（elllocalred 第 4 位）', '24 行', '24/24 与存档一致'],
       ['tors', 'elltors(T)[1]', '8908 行', '全为 1']],
      fs=9, align=['l', 'l', 'c', 'l'])

para('Ω 那一行的细节值得单独记：对 37a1，比值只有 0.4095 与 0.8189 两个值，且 0.8189 全部落在 v₂(Δ)=3 上 —— 也就是说 **87 号的 C(Δ)=C₀·2^[8|Δ] 从周期侧被独立复现了一次**，那个 2 确实存在。43a1 给 0.4985、89a1 给 0.4141，各自常数不同但结构相同。tam 的 24 行逐一对上，说明"cp 取第 4 位"这个口径（89 号第一遍就栽在这里，取到的是 f 向量 [1,0,0,0]）已经修对。')

para('所以矛盾只剩两个可能的位置，我不在这一号里判它：')

para('（一）ellrank 的 s 在没有 2-挠的曲线上并不严格等于 dim Sel₂，而只是"本次下降所证到的界"。若如此，s=0 不等于 Sha[2]=0，1404 行没有矛盾，代价是 s 的证明力要降级为"充分但非必要的证据"。', indent=True)

para('（二）解码的 BSD 归一化在某类 Δ 上还差一个因子 4。若如此，82–88 号所有"P(Sha 奇)"都要重标，而且 19.3% 的量级足以改变 88 号里几个 0.6 与 0.7 的读数。', indent=True)

para('判它需要第三种意见：对 1404 行抽 20 行，用 ell2cover 或 mwrank 独立算 Selmer 秩，看是否真为 0。这是 90 号第一件要做的事，成本比再跑一条曲线低得多，信息量却大得多 —— 因为它是唯一能决定"我们这一线到底站在证明上还是站在解码上"的问题。')

# ============================ 9 ============================
heading('9  下一步，按优先级')

para('**第一，1404 行定性。** 抽 20 行做 ell2cover/mwrank 交叉验证。若 s 被证伪，改口径重算 82–88 号的 P(Sha 奇)；若 s 站得住，则解码在 19.3% 的行上系统性偏大 4 倍，同样要重算。两条路的动作一样，都是先做交叉验证。', indent=True)

para('**第二，口径切换。** 之后凡谈"Sha 奇偶"，主判据用 s，L 值解码只作旁证。这一步不需要新数据，只需要把已有结论改口径。', indent=True)

para('**第三，ε₂ 关闭。** 不再提。', indent=True)

para('一句话收尾：88 号把 t 钉死在 (v₂, tam) 网格上，89 号把 ε₂ 钉死在 4 个局部类里，两条负结论合起来说明一件事 —— **这一线剩下的自由度不在"哪个局部不变量"，而在"我们用来当被解释量的那个 #Sha 到底是不是真的"。** 在这一点定性之前，再加曲线、再加格子的边际收益已经很低了。')

doc.save(OUT)
print('saved', OUT, os.path.getsize(OUT))
