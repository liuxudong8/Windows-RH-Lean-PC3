# -*- coding: utf-8 -*-
"""生成 69 号 docx：ℓ 的闭式：从“拿不到的参数”到两个取值"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\69_l的闭式_从拿不到的参数到两个取值.docx'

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
r = p.add_run('69 号　ℓ 的闭式：从“拿不到的参数”到两个取值')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(12)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('四个定位、一条等差数列、以及 g₀ 为什么只看到一个常数')
set_run_font(r, cn='楷体', size=12)

para('一句话：68 号说 ℓ 拿不到，那是停在阅读指南层面的判断。进到源码后，ℓ 是 '
     'lowColumnCount，而它吃进去的权重图 columnCount 只有三支非零、第三支是等差数列。'
     '由此 ℓ 有闭式，量级 O(j r⁸)，并且位依赖塌成两个取值。g₀ 里那一大块“矮列扣除”，'
     '本质上是一个三项常数。')

heading('1　四个定位', 1)

para('先交代档案。源码取自 GitHub lsernau/grh-lean，commit 72fead10，Apache-2.0，'
     '可读版约 30 万行、精简版约 7.6 万行，1627 个文件。下表的行号均按该 commit。')

caption('表 1　四项动作的落点')
table([
    ['动作', '文件', '行', '声明'],
    ['lift 定义', 'New/UpperBound/Objects/LiftChains.lean', '67', 'New.chain'],
    ['theta 核阶数', 'New/UpperBound/Kernels/ThetaLiftGauge.lean', '369', 'smul_mem_raises_of_dvd'],
    ['g₀ 的声明', 'New/Derivatives/Divisibility/Count.lean', '422', 'predictedDivisibility'],
    ['ℓ 的定义', 'New/Derivatives/Divisibility/Count.lean', '404', 'lowColumnCount'],
], widths=[3.0, 7.4, 1.6, 4.0], aligns=[L, L, C, L], font=9.5)

para('lift 是复合：chain Φ j = compUpTo (fun j ↦ (k j).lift (Φ j))，每层是一个 '
     'Kernel (n j) (n (j+1)) κ (e j) (e (j+1)) (K j) (S j)，群是有限 adel 酉群 Gf E (n j)。')

para('theta 核的阶数不是常数，由权重 IsLiftWeight n n′ κ eb e 决定：权重图每一列取一个 column '
     'minor，相乘得多项式 P，再以 P(∂) 作用在核的幂级数上、在原点取值。同一条引理给出分母能消掉的量，'
     '写成一个整除条件 d·(N·p_d)^L ∣ M，其中 L 是“高度低于 card n′ 的列中的格子数”。'
     '这个 L 就是 ℓ 的同族量。')

heading('2　参数体系', 1)

para('整条链的参数集中在 AdmissibleData.lean 与 Parameters.lean。先把它们列出来，后文全部要用。')

caption('表 2　链的参数')
table([
    ['符号', '含义', '取值'],
    ['r', '基础秩，奇数', '自由参数'],
    ['m', 'lift 层数，偶数', '自由参数'],
    ['t', '块长', '5r'],
    ['k', '起始秩偏移', 'r + 1 − m'],
    ['Δ', '相邻权重间隙', '2r⁸（halfGap = r⁸）'],
    ['n_j', '第 j 层秩', 'k + j(t + 1)'],
    ['κ_j', '第 j 层权重', 'κ + (j + 1/2)Δ'],
], widths=[2.0, 7.0, 7.0], aligns=[C, L, L], font=9.5)

para('权重本身不是常数表。shiftedWeight i σ = weight σ + (i+1)·halfGap，'
     'liftWeight j σ = shiftedWeight (2j) σ，展开就是 κ_j = κ + (j + 1/2)Δ，与文档一致。'
     '而 weight 由 weight_eq 钉死：b-位取 b，其余位取 a/x₁，其中 a = x·b。')

para('顺带记一个新发现：jetSize j = log j! + j·log(M/Ω)，而 '
     'bigOmega = exp(chowlaSelbergConst d)·(2π/√|disc E|)。'
     '这就是 67 号说的“log a! 被 Chowla–Selberg 周期修正”，现在有 Lean 声明为证，不必再靠阅读指南转述。')

heading('3　columnCount：权重图只有三支', 1)

para('这是全部推导的地基。Weights.lean 第 53 行：')

formula('columnCount τ h = if h = 1 then (a if τ ∈ aPlaces else 0)')
formula('else if h = k then liftWeight 1 τ − (k + t + 1)/2')
formula('else if k < h ∧ (t + 1) ∣ (h − k) then gap − (t + 1) else 0')

para('译成数学语言：在无穷位 τ 上，高度为 h 的列数只有三种可能。')

caption('表 3　权重图的列分布')
table([
    ['h 的取值', 'κ(τ, h)', '条件'],
    ['h = 1', 'a', 'τ 是 a-位'],
    ['h = 1', '0', 'τ 不是 a-位'],
    ['h = k', 'κ₁(τ) − (k + t + 1)/2', '恒非零支'],
    ['h = k + i(t+1), i ≥ 1', '2r⁸ − 5r − 1', '恒非零支'],
    ['其余 h', '0', '—'],
], widths=[5.0, 6.0, 5.0], aligns=[L, C, L], font=9.5)

para('注意第三支：高度按 (t+1) = 5r+1 等差递增，每支的列数是常数 2r⁸ − 5r − 1。'
     '整张权重图除 h=1 与 h=k 两处，就是一条等差骨架。')

heading('4　ℓ 的闭式', 1)

para('lowColumnCount 的定义是排除 h=1 之后的列数和：')

formula('ℓ_τ = ∑_{h < N, h ≠ 1} κ(τ, h)')

para('把表 3 代进去，只剩 h=k 与 h=k+i(t+1) 两类。设 N = card n′ = n_{j+1} = k + (j+1)(t+1)，'
     '则第三支的项数 J 由 i(t+1) < (j+1)(t+1) 给出。')

para('这一步是整篇的关键，值得写清楚：不等式两边同除 t+1，得 i < j+1，而 i 从 1 起取整数，'
     '所以 i ∈ {1, …, j}，个数恰好是 j。')

formula('J = j')

para('于是')

formula('ℓ_τ = [κ₁(τ) − (k + t + 1)/2] + j·(2r⁸ − 5r − 1)')

para('再代入 κ₁(τ) = w(τ) + 3r⁸（因 liftWeight 1 = weight + 3·halfGap）、'
     'k = r+1−m、t = 5r，并注意 (k+t+1)/2 = 3r + 1 − m/2（m 为偶数，此项为整数）：')

formula('ℓ_τ = w(τ) + (2j + 3)·r⁸ − (5j + 3)·r − (j + 1) + m/2')

para('这是一条完全显式的多项式，参数只有 (j, r, m) 与位权 w(τ)。校验一下增量：'
     'j 加一，ℓ 增加 2r⁸ − 5r − 1，正好是骨架每支的列数，自洽。')

heading('5　位依赖塌成两个值', 1)

para('上式最值得注意的是它的结构：除了 w(τ) 一项，其余全部只依赖 (j, r, m)，与位无关。'
     '而 w 由 weight_eq 只取两个值。')

caption('表 4　ℓ 的全部取值')
table([
    ['位类', 'ℓ_τ'],
    ['τ ∈ bPlaces', 'b + (2j+3)r⁸ − (5j+3)r − (j+1) + m/2'],
    ['τ ∉ bPlaces', '(a/x₁) + (2j+3)r⁸ − (5j+3)r − (j+1) + m/2'],
], widths=[4.0, 12.0], aligns=[L, L], font=9.5)

para('所以整条链上 ℓ 只有两个值，差值恒为 b − a/x₁。')

para('这一条直接作用到 g₀ 上。g₀ 的表达式里 a′_τ = ℓ_τ 出现两次，一次作为 a′_{τ′} 被减，'
     '一次作为 −a′_τ/p^e。既然 ℓ 的位依赖只剩 w，那么')

formula('ℓ_τ − ℓ_{τ′} ∈ {0, ±(b − a/x₁)}')

para('只有三个可能值。也就是说，g₀ 里“矮列扣除”这一大块，不是逐位变化的函数，'
     '而是一个三项常数加上与 p^e 有关的系数。')

heading('6　g₀ 的现状', 1)

para('predictedDivisibility 的原文（Count.lean 第 422 行，取 ℝ 值）：')

formula('g₀(p) = v(π_p)·∑_{e∈I_p} ∑_τ [ (a_τ/p^e − a_{τ′} − a′_{τ′})₊ + (l_τ/p^e − l_{τ′})₊ − a′_τ/p^e ]')

para('p = d 时再减 (1/2)∑_τ [min(a_τ, a_{τ′}+a′_{τ′}) + a′_τ + min(l_τ, l_{τ′})]。'
     '其中 a_τ = heightOneColumns、a′_τ = lowColumnCount、l_τ = lowBoxCount，'
     'I_p 在 p 惯性时是奇数集、p = d 时是全 e ≥ 1、p 分裂时为空。')

para('四个量里 a_τ 只有两个取值（a 或 0），a′_τ 只有两个取值（表 4），'
     'l_τ 是同一套求和：')

formula('l_τ = k·(κ₁(τ) − (k+t+1)/2) + (2r⁸ − 5r − 1)·(j·k + (t+1)·j(j+1)/2)')

para('它的位依赖同样只剩 w(τ)。所以 g₀ 现在是可代数的：给定 (r, m, j, p, 位的 b/a 分布)，'
     '每一项都能写成初等表达式，不再有任何不确定的解析量。')

heading('7　边界与结论', 1)

para('一、四个动作全部落地：lift、theta 阶数、g₀、ℓ 都有确定的文件、行号与声明名。')

para('二、ℓ 不是黑箱。columnCount 只有三支非零，第三支是等差骨架，由此 ℓ 有闭式 '
     'ℓ = w + (2j+3)r⁸ − (5j+3)r − (j+1) + m/2。')

para('三、骨架项数 J = j，是 (j+1)(t+1) 与 i(t+1) 比较的直接结果，不是估计。')

para('四、ℓ 的位依赖只有两个值，g₀ 里的矮列扣除塌成三项常数。这是本轮最实用的一条，'
     '它把 g₀ 的复杂度从“按位求和”降到“按位类求和”。')

para('五、jetSize 里的 bigOmega 就是 Chowla–Selberg 常数乘 2π/√|disc E|，'
     '67 号那条“命中”现在有 Lean 声明作证。')

para('必须写清一条边界：以上全部属于 RH 证明内部的结构，与 62 至 68 号的 GZ 数值线没有交集。'
     '68 号收口的是 43a1 上的 L/Ω 与 SHA，69 号打开的是权重图与整除性增益，两者只共享“周期作为单位”'
     '这一层原理，不共享任何计算。不要把两边的结论互相搬运。')

para('下一步很窄：把 l_τ 的位类求和与 I_p 的分情形（惯性、p=d、分裂）逐项乘出来，'
     '得到 g₀ 在三个位类上的显式分片。那是一次纯代数展开，没有新的结构问题。')

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(18)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('全文完')
set_run_font(r, cn='宋体', size=10.5)

doc.save(OUT)
print('saved', OUT)