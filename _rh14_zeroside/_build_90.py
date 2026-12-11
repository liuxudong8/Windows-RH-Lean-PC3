# -*- coding: utf-8 -*-
"""89 号构建：ε₂ 不是那个变量"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\90_Sel2的第三种意见.docx'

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
r = p.add_run('90 号：Sel₂ 的第三种意见')
set_run_font(r, '黑体', 19, True)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(16)
r = p.add_run('ell2cover 与 L 值解码在 7962 行上逐行一致，以及一个把比例抬高了 7.7 点的筛选')
set_run_font(r, '黑体', 12, False)

heading('1  结论')

para('89 号留了一个 1404 行的窟窿：s=0 却有 19.3% 的 #Sha 为偶，两边不能同真。这一号把它填了，结论是**解码是对的、s 是错的**。')

para('（一）**nCv ≥ 2 当且仅当 #Sha 为偶，7962/7962，零例外。** nCv 是 ell2cover 返回的非平凡 2-covering 个数，也就是 dim Sel₂。这是一条只用 2-descent、不碰 L 值、不碰 BSD 的判据。')

para('（二）**89 号那 1404 行没有矛盾。** 它们确实有非平凡的 Sel₂ 类，Sha 确实非平凡。矛盾来自 ellrank 的 s：同一个 s=0 下，1404 行 nCv=2、5855 行 nCv=0，所以 s 根本不是 dim Sel₂。')

para('（三）**89 号第 7 节的证明要撤。** 那里的关键一步"2-descent 的秩上界就是 dim Sel₂"是错的。结论 s=2 ⟹ Sha 偶 仍然成立（703/703），但它现在是经验事实，不再是证明。第 8 节整节作废。')

para('（四）**新发现一个筛选偏差。** 933 行解码失败全部落在 nCv≥2 上（933/933），非随机。也就是说我们的有效样本是被"#Sha 为偶"筛过的补集，P(Sha 奇) 从全样本口径的 65.8% 被抬到 73.5%，抬了 7.7 个点。82–88 号里所有"奇的绝对比例"都要按这个量级重读。')

para('（五）全表唯一一行 dim Sel₂=4（37a1，d=−15611）恰好就是解码失败的那一行。')

heading('2  ell2cover 是什么，口径怎么定')

para('PARI 2.19.1 有 ell2cover(T)，返回该曲线 2-coverings 的生成元列表，长度就是 dim Sel₂。在 rank 0、tors=1 的前提下 Sel₂ ≅ Sha[2]，于是 nCv 同时是 dim Sha[2]：nCv=0 表示 Sha[2]=0，nCv=2 表示 Sha[2]=(Z/2)²。奇偶这件事，它是直接读出来的。')

para('成本是决定性的：全量 8908 行、32 进程，墙钟 1.5 秒，约 5 ms/行，比 ellrank 还便宜，而且给出的是更强的量。')

para('我没有一上来就全量跑，先在三个 |Δ| 档（<3000、<15000、其余）× 三个 s 组上抽了 28 行做校准，28/28 与解码的奇偶一致，单行耗时最长 16 ms，确认无性能陷阱之后才铺开。')

caption('表 1  抽样校准（28 行，三档 |Δ|）')
table(['抽样组', '行数', 'nCv=2 的行数', 'nCv=0 的行数', '与解码一致'],
      [['s=0 且解码为偶', 12, 12, 0, '12/12'],
       ['s=0 且解码为奇', 12, 0, 12, '12/12'],
       ['s=2', 4, 4, 0, '4/4'],
       ['合计', 28, 16, 12, '28/28']])

heading('3  主结果：nCv 与 #Sha 奇偶的逐行同一')

caption('表 2  nCv 与 v₂(#Sha)（7962 有效行）')
table(['nCv', '行数', 'v₂(#Sha) 分布', '判读'],
      [['0', 5855, '{0: 5855}', 'Sha[2]=0，#Sha 为奇'],
       ['2', 2107, '{2: 1404, 4: 578, 6: 118, 8: 7}', 'Sha[2]=(Z/2)²，#Sha 为偶'],
       ['4', 1, '解码失败', 'dim Sel₂=4，全表唯一']],
      fs=9.5, align=['c', 'c', 'l', 'l'])

para('一致性 7962/7962，不一致 0 行。这里要强调它不是"高度相关"：nCv=0 的 5855 行 v₂ 全部为 0，nCv≥2 的 2107 行 v₂ 全部 ≥ 2，中间没有一行越界。')

para('顺带一个容易被误读的点：**nCv=0 不等于 #Sha=1。** 那 5855 行里 √#Sha 的取值是一串奇数，1 有 2586 行、3 有 1452 行、5 有 752 行、7 有 399 行，一直到 41（1 行）。所以 nCv 判的是"奇/偶"，判不了"平凡/非平凡"；#Sha 的大小仍然只有 L 值解码能给。')

caption('表 3  nCv=0 组的 √#Sha 分布（前段）')
table(['√#Sha', '1', '3', '5', '7', '9', '11', '13', '15', '17', '19', '≥21'],
      [['行数', 2586, 1452, 752, 399, 238, 142, 82, 51, 37, 33, 133]],
      fs=9, align=['c'] * 12)

heading('4  对 89 号的更正')

para('把 nCv 与 s 放在一起，问题就一目了然：')

caption('表 4  nCv 与 s 的列联（有效行）')
table(['(nCv, s)', '行数', '含义'],
      [['(0, 0)', 5855, '两者一致：Sel₂ 平凡'],
       ['(2, 0)', 1404, '冲突：Sel₂ 非平凡，s 却说 0'],
       ['(2, 2)', 703, '两者一致：s 抓到了']],
      fs=9.5, align=['c', 'c', 'l'])

para('s 在 19.3% 的行上漏报了非平凡的 Selmer 类。所以 s 不是 dim Sel₂，它只是"这次下降证到了什么"的粗界——很可能它报的是"能否把秩证成 0"，而不是"Selmer 群有多大"。这一点 PARI 的文档没有说清，我们也不打算靠猜，直接换量。')

para('89 号的更正有三处：')

para('第 7 节那句"2-descent 的秩上界就是 dim Sel₂，于是 s=2 意味着 dim Sha[2] ≥ 2"——前提错。s=2 ⟹ Sha 偶 这个事实保留（703/703），但它的证明要改成用 nCv。', indent=True)

para('第 8 节"那 1404 行：矛盾没有被消除"——整节作废。没有矛盾，是 s 的语义问题，解码站得住。', indent=True)

para('第 9 节的"若 s 被证伪，改口径重算 82–88 号"——s 确实被证伪了，但方向反了：要改的不是解码的奇偶列，而是"s 可以当判据"这个用法。', indent=True)

para('**记一条规矩：以后判 Sel₂ 只用 nCv，不用 s。**')

heading('5  933 行解码失败不是随机的')

para('这一条是跑完全量才看出来的，比 1404 行那件事更影响我们所有的比例。')

para('933 行（tam 列记为 0、L 值解码返回全 0）的 nCv 分布是：nCv=2 有 932 行、nCv=4 有 1 行、nCv=0 一行都没有。而有效样本里 nCv≥2 的基准率是 2107/7962 = 26.5%。933 行全部落在 26.5% 那一侧，随机发生的概率是 0.265 的 933 次方——不是小概率，是不可能。')

para('机制大概率是数值的：nCv≥2 意味着 Sha 非平凡，m=√#Sha 偏大（nCv=0 组里 m 都能到 41，nCv=2 组里最大到 24），扭曲 L 值在 1 处收敛需要的项数更多，原来的采集参数不够，于是返回 0。这批行不是"数据坏"，是"算力不够"。')

para('后果要算清：')

caption('表 5  筛选偏差的量化')
table(['口径', '分母', 'P(#Sha 奇)', '说明'],
      [['有效行（82–88 号实际用的）', 7962, '5855/7962 = 0.7354', '偏高'],
       ['全枚举（把 933 行按偶计入）', 8895, '5855/8895 = 0.6582', '真实量级']],
      fs=9.5, align=['l', 'c', 'c', 'l'])

para('也就是说，凡是 82–88 号里报过的"某格 P(Sha 奇) = 0.61 / 0.69 / 0.90"这类**绝对水平**，都要下调约 7.7 个百分点才是全枚举口径；而格子之间、曲线之间的**比较**不受影响，因为筛选对所有人一视同仁。88 号里那些 0.6119 对 1.0000 的对照，结论不变；但如果哪天要跟文献里的绝对密度对齐，必须用 65.8% 这个数。')

para('还有一个更细的点：nCv=0 组里 m 的最大值是 41，说明 #Sha 可以大到 1681 而 Sha[2] 全平凡。这跟"Sha 通常是 2-群"的直觉相反，值得记一笔——**在我们的样本里，Sha 的 2-部分是"要么平凡、要么至少 (Z/2)²"的二分，不存在"只有 Z/2"的中间态**（那需要 dim Sha[2]=1，而 Sel₂ 上的交错配对禁止奇数维，这跟我们观测到的 nCv ∈ {0,2,4} 完全吻合）。')

heading('6  一并关掉的地基问题')

para('这一轮把 82–88 号悬着的几个口径问题一起处理了，现在列清：')

para('（a）**tors**：8908/8908 行 |E^Δ(Q)_tors| = 1，BSD 右端的 |tors|² 恒为 1。', indent=True)

para('（b）**w**：8908/8908 行 w=+1，与"只取 L≠0"自洽；ε∞=−1 三曲线一致。', indent=True)

para('（c）**Ω**：直接算扭曲极小模型的 T.omega[1]，与 Ω(E)/√|Δ| 的比值只有两个值，且恰为 2^[8|Δ]，87 号的 C(Δ)=C₀·2^[8|Δ] 从周期侧独立复现。', indent=True)

para('（d）**tam**：独立重算 ∏cp（p 取遍 NΔ），24 行抽样零错。', indent=True)

para('（e）**奇偶**：解码的 #Sha 奇偶与 2-descent 逐行一致（本节表 2），解码没有 4 倍误差。', indent=True)

para('最后这条补掉的正是 88 号那个盲区：整平方检验对 4 倍误差是瞎的（4c² 还是平方）。现在我用一个完全不经过 L 值的量做了独立对照，这个盲区才算真关上。这一步本该在 88 号之前做。')

heading('7  下一步')

para('**第一，补那 933 行的解码。** 提高 L 值计算的项数/精度重跑，把样本补成 8895 行的全枚举。这是纯工程量，但它能让所有绝对比例回到无偏口径。', indent=True)

para('**第二，看那唯一的 nCv=4 行。** 37a1、d=−15611，全表唯一 dim Sel₂=4，且解码失败。它是 dim Sha[2]=4 的唯一标本，单独把它算出来，成本极低。', indent=True)

para('**第三，nCv 只能二分，往上的路不在曲线数量上。** 要拿到 v₂(#Sha) 的具体值而不靠 L 值，需要 4-descent 或 Sel₂ 的配对结构；再加曲线只会重复"0 或 2"这个二分。这是这一号真正的方法论结论：**我们已经把"Sha 有没有 2-部分"这件事做成了可计算量，剩下的"有多大"仍然只有 BSD 一侧能给。**')

para('一句话：89 号那个窟窿是我自己挖的（错在把 s 当 dim Sel₂），90 号把它填上，顺手发现了 7.7 点的筛选偏差。往前走的代价不再是算力，而是"哪些量可以脱离 BSD 独立计算"这件事本身。')

doc.save(OUT)
print('saved', OUT, os.path.getsize(OUT))
