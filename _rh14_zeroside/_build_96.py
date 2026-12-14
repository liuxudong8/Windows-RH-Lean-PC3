# -*- coding: utf-8 -*-
"""89 号构建：ε₂ 不是那个变量"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\96_3部的证书.docx'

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
r = p.add_run('96 号：3-部的证书')
set_run_font(r, '黑体', 18, True)
p2 = doc.add_paragraph()
p2.paragraph_format.space_after = Pt(14)
r = p2.add_run('F3 做不成真 3-下降，但把「3-部藏进指数 3 子格」这个漏洞堵死了')
set_run_font(r, '宋体', 11.5, False, RGBColor(0x55, 0x55, 0x55))

heading('一、F3 原本要做什么，为什么做不成', 1)
para('F3 的原话是「用 3-下降在秩 2 层单测 3-部」。目标很清楚：94 号的 3-部那一句是从总 #Sha 反推的，'
     '需要一个不用 L 值的独立测量。这一条今晚做不成，原因有三层，都得写清楚，不能含糊过去。')
para('**第一层，工具没有。** PARI 2.19 的下降工具只有 2-cover（ell2cover）与 2-下降（ellrank）。'
     '没有 3-Selmer，没有 3-cover，也没有任何「3-下降」入口。这不是没找到，是确实不存在。')
para('**第二层，同源下降这条路在本次两条曲线上是关的。** 3-同源下降要求曲线有有理 3-挠点，'
     '而 37a1 与 67a1 的挠群都平凡（elltors 给 1）。基曲线没有 3-同源，其二次扭曲也不会有：'
     '扭曲不改变挠群结构在「有无 3-挠」这一层上的事实。所以「用 3-同源把 Selmer 拆成两半」这条捷径直接排除。')
para('**第三层，真 3-下降的量级不对。** 无 3-同源的 3-下降要在 3-除法域 K = Q(E[3]) 上做，'
     'K 的次数是 48（GL₂(F₃) 的阶）。要在 K 上算类群、算局部条件、再拼出 Sel₃ 的子群，'
     '这是几周的工程量，不是一夜。硬凑出来的东西只会是一个假的独立测量——而这正是本项目已经犯过三次的错误形状。')
para('所以下面换了一个方向：不去独立测 3-部，而是去堵 94 号 3-部那一句里唯一的逻辑缝隙。')

heading('二、缝隙在哪：解码测的是 #Sha/I²，不是 #Sha', 1)
para('秩 2 的 BSD 首项写作')
formula('L\'\'(1)/2 = Ω · Reg · tam · #Sha / |tors|²')
para('解码时用 ellrank 给出的两个点 P₁, P₂ 算 Reg = det(高度阵)。但这两个点只生成 Mordell–Weil 群的一个子格 Λ，'
     '指数 I = [E(Q) : Λ] 一般大于 1，而')
formula('Reg(Λ) = I² · Reg(E)')
para('于是解出来的 #Sha 是')
formula('#Sha_dec = #Sha_true / I²')
para('**只要 3 整除 I，解码就把 #Sha 的 3-部整体丢掉 9 倍。** 具体地说：#Sha = 9 会被读成 1，'
     '与 #Sha = 1 完全不可区分。这就是 F3 想防的那个洞，而且它不需要任何新现象就能出现——'
     '只要 ellrank 恰好返回一个指数 3 的子格。')
para('这不是假想。67a1 的 d = −22395 当年解码给 1/9，正是这么来的：该行 tam = 16，'
     '本次重算 m² = 0.1111111…（= 1/9），配合指数 3 得 #Sha = 1。'
     '换句话说，1/9 这个数不是「Sha 有 3-部」的证据，是「基缺了一个 3」的证据。')

heading('三、判据：8 个组合 + 单素证书', 1)
para('把「Λ 在 3 处饱和」翻译成一个能算的条件。Λ 不饱和于 3，等价于存在 Q ∈ E(Q)、Q ∉ Λ 而 3Q ∈ Λ，'
     '等价于 Λ/3Λ 到 E(Q)/3E(Q) 的映射有非零核。Λ/3Λ 有 9 个元素，非零的 8 个正是')
formula('S = aP₁ + bP₂ ,   (a,b) ∈ {0,1,2}² \\ {(0,0)}')
para('于是：**Λ 在 3 处饱和 ⟺ 这 8 个点没有一个在 E(Q) 里被 3 整除。**')
para('每个「不被 3 整除」都有一个单素证书，逻辑是单向的、不需要任何假设：')
para('若 S = 3Q 于 E(Q)，则对任意好素数 p，S̄ = 3Q̄ 于 E(F_p)。所以只要找到**一个** p 使 S̄ ∉ 3E(F_p)，'
     '就证明了 S ∉ 3E(Q)。反过来不成立（局部处处可除不代表整体可除），但那正是我们要的：'
     '我们只需要「不可除」的证书，不需要「可除」的证明。')
para('计算 S̄ ∈ 3E(F_p) 的办法：取 p 使 3 | #E(F_p) 且 E(F_p) 循环，则 3E(F_p) 是 N/3 阶子群，于是')
formula('S̄ ∈ 3E(F_p)  ⟺  (N/3)·S̄ = O')
para('这一步只用标量乘，不用离散对数，也不依赖任何 L 值。')

heading('四、三段自检', 1)
para('判据必须先证明它不会给出假证书，否则后面所有数字都没意义。三段自检如下。')
caption('表 1　判据的三段自检')
table(['检验', '构造', '期望', '实测'],
      [['互斥性', 'P 与 3P（后者必可除）', 'certify(P)=1，certify(3P)=0', '通过'],
       ['已知指数 3 行', '67a1, d = −22395', '恰好 2 个组合失败', 'bad = 2，通过'],
       ['饱和基重算', '67a1, d = −17603', '换到饱和基后 m² = 1', 'm² = 1.0000…，通过']],
      widths=[3.2, 6.2, 5.6, 4.4], align=['l', 'l', 'l', 'l'])
para('**互斥性**：取 d = −39944 的第一个生成元 P，certify(P) = 1（在 p = 13 给出证书，此时 N = 12、'
     '(N/3)·P̄ ≠ O），而 certify(3P) = 0——3P 在每一个被检验的素数上都给 O，也就是「可除」，'
     '判据正确地拒绝给它证书。这一条排除「判据恒真」这种最坏情况。')
para('**已知指数 3 行**：−22395 的失败组合恰是 (1,1) 与 (2,2)，即 P₁+P₂ 及其倍 2；其余 6 条全部通过。'
     '一个指数 3 的子格在 Λ/3Λ 里恰有 2 个非零类落到 3E(Q)，实测正好 2 个。'
     '判据独立地、且仅凭局部信息，把那个指数 3 重新找了出来。')
para('**饱和基重算**：−17603 在首轮抽样里给 bad = 2。重跑一次拿到另一个基，bad = 0，且')
formula('m² = 0.9999999999999999999999999999999999999')
para('即 #Sha = 1，与该行 nCv = 2（dim Sha[2] = 0，Sha 只能取奇阶）一致。'
     '所以那一行的「失败」是基的选择问题，不是曲线有 3-部。')

heading('五、全量结果', 1)
para('样本：67a1 的全部 140 个秩 2 行（2/2/2 组）＋ 37a1 的 786 行中每 5 行取 1，共 158 行，合计 298 行。'
     '每行对 8 个组合各求一个证书，素数从 5 取到 250（ℓ=3）或 400（ℓ=5）。')
caption('表 2　3-饱和与 5-饱和的证书结果')
table(['素数 ℓ', '抽样次数', '曾测到的行', '每次都饱和', '至少一次失败', '三次都失败'],
      [['ℓ = 3', '3', '248', '244（98.39%）', '4（1.61%）', '0'],
       ['ℓ = 5', '1', '247', '247（100%）', '0', '0']],
      widths=[2.4, 2.6, 3.2, 4.0, 4.2, 3.4], align=['c', 'c', 'c', 'c', 'c', 'c'])
para('分曲线看：37a1 可测 108 行，三抽样全饱和 107（99.07%）；67a1 可测 140 行，全饱和 137（97.86%）。'
     '另有 50 行在三次抽样里都没能拿到两组独立生成元（ellrank 未证出秩 2 或只给一个点），属于覆盖缺口，'
     '不是判据失败。')
para('**关键结论在最后一列**：没有任何一行在三次抽样里都失败。也就是说，'
     '凡是「失败」的行，换一次抽样就拿到饱和基。这意味着 3-不饱和不是曲线的性质，而是某次抽样的基的性质。')
caption('表 3　四次失败明细（三次抽样的 bad 值）')
table(['曲线', 'd', '三次的 bad', '读法'],
      [['37a1', '−16431', '0, 0, 2', '第三次抽到指数 3 的基'],
       ['67a1', '−22395', '0, 2, 0', '第二次抽到指数 3 的基（当年解码也是这一类）'],
       ['67a1', '−17603', '2, 2, 0', '两次失败、一次饱和，饱和那次 m² = 1'],
       ['67a1', '−6739', '0, 0, 2', '第三次抽到指数 3 的基']],
      widths=[2.2, 3.0, 4.0, 8.6], align=['c', 'c', 'c', 'l'])
para('成本：三次抽样合计 4.8 秒（298 行 × 3），ℓ=5 单次 1.6 秒。这张表是廉价的，'
     '以后每次解码都可以顺手跑一遍。')

heading('六、一个必须记住的方法学事实：ellrank 的基是随机的', 1)
para('同一行连跑三次，第三次给了不同的点：')
formula('run 1, 2 :  P₁ = (790969009479/3728761, 623223128838692328/7200237491)')
formula('run 3    :  P₁ = (500155/9, 27560780/27)')
para('两个基都在 E(Q) 里，差一个有限指数。这个事实有三条后果，都必须写进口径：')
para('1. **证书不能跨批引用。** 某行「3-饱和」是对某一批具体的点说的，换一批点要重证。'
     '所以正确做法是把证书与解码绑在同一次运行里，而不是引用历史结论。')
para('2. **「m 不是整平方」先怀疑基。** 本次若不是先做 ℓ=3 自检，−17603 会被读成一个「#Sha 异常」的行。'
     '实际上只要补一次抽样就回到 m² = 1。此后任何 m 的偏差，先查 2-部与 3-部的一致性，再谈物理。')
para('3. **1/9 这类数值从此有了制度化的解释。** 它不再需要个案解释（「这次是 k=3 子格」），'
     '而是判据输出的一部分：bad = 2 就是指数 3，bad = 0 就是没有。')

heading('七、对 94 号的处置', 1)
para('94 号 §3 的表 3 写着「3-部在秩 0 层 24–26%，秩 2 层几乎全为 1」。这一句今晚得到的是**加固，不是削弱**，'
     '但要换一种写法：')
para('**原写法**：秩 2 层 #Sha = 1 占 924/926，故 3-部也消失。')
para('**新写法**：秩 2 层的每一次解码，其基底都可证在 3 处饱和（248 行中 244 行三抽样全过，'
     '其余 4 行换抽样即过，无一行恒失败），因此在 3 处不存在系统性低估；'
     '实测的唯一非整平方值（1/9）经证书判定为指数 3 的基，修正后 #Sha = 1。'
     '5-部同样可证（247/247）。')
para('两者说的不是同一件事。原写法是一个统计陈述，新写法是一个**逐行的、带证书的**陈述。'
     '94 号那两个数（p₂ = 0.216%、924/926）不变，但现在它们背后有一个可复核的机制，'
     '而不是一个默认假设。')
para('**必须写清的残留缝隙**：这份证书证明的是「解码的 3-部没有被基吃掉」，'
     '不是「Sha[3] 独立测出来是 0」。真正的独立测量仍然需要 3-下降，那还是没做，也还是做不了。'
     '换句话说，我们把「可能假」变成了「在 3 这一支上不会假」，但没有把它变成「另一个仪器也说是 0」。')

heading('八、一次差点成真的假发现，以及拦住它的东西', 1)
para('这一节必须写，因为它是本段最实用的收获。')
para('重算 −22395 时我手填了 tam = 4，而该行真值是 16。于是 m² 算出 0.4444…（= 4/9），'
     '配合判据给的「指数含 3」，顺理成章地得到 #Sha = 4——一个看起来很漂亮的新发现：'
     '秩 2 层第一个非平凡 Sha。')
para('拦住它的不是数学直觉，是一条旧恒等式：该行 nCv = 2，故 dim Sha[2] = 0，故 #Sha 必须是奇数。'
     '而 4/9 乘任何整数平方都给不出奇数（9·4/9 = 4 是偶数，36·4/9 = 16 也是偶数）。'
     '矛盾立刻暴露，回头查 tam 才发现在存表里写着 16。用真值重算 m² = 1/9，配指数 3 得 #Sha = 1，与 nCv = 2 完全一致。')
para('教训一句话：**任何来自 L 侧的新数值，先过 2-部的奇偶校验。** '
     'nCv = rank + dim Sha[2] 是恒等式，它不提供新信息，但它是一道不会错的闸门；'
     '一个漂亮的 L 侧结论如果过不了这道闸门，九成是某个输入常数错了，不是世界错了。'
     '这一条应当前置到所有后续计算，成本为零。')

heading('九、余下可做的', 1)
para('1. **补 50 行的覆盖缺口。** 这些行在三次抽样里都没给出两组生成元。可以把 ellrank 的 effort 调大，'
     '或换用 4-下降的返回点，成本中等。')
para('2. **把证书并入解码流水线。** 现在它是旁挂的；正确位置是在算出 m 之后立刻跑 8 组合，'
     '凡 bad > 0 就换基重算，直到 bad = 0 或放弃该行。这样 1/9 这类值从此不会进入统计。')
para('3. **ℓ = 7 及以后。** 同一套代码改一个常数即可。真正需要担心的不是 3，而是「总量级」这句话'
     '在 5、7、11 上是否同样成立；94 号目前只测到 3（和本轮的 5）。')
para('4. **真 3-下降。** 仍然没做。若要做，最现实的路线是找一族有 3-同源的曲线做对照，'
     '在那一族上做同源下降，先验证「3-部在秩 2 层确实稀薄」这个现象在可控工具下成立，'
     '再把结论搬回本族。这是下一段主线，不是这一夜的活。')

doc.save(OUT)
print('saved', OUT)
