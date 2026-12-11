# -*- coding: utf-8 -*-
"""89 号构建：ε₂ 不是那个变量"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\95_主线总结.docx'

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
r = p.add_run('95 号：主线总结')
set_run_font(r, '黑体', 18, True)
p2 = doc.add_paragraph()
p2.paragraph_format.space_after = Pt(14)
r = p2.add_run('73–94 号的账：建起了什么、测到了什么、走错了什么，以及为什么现在该停')
set_run_font(r, '宋体', 11.5, False, RGBColor(0x55, 0x55, 0x55))

heading('零、结论先行', 1)
para('可以告一段落。理由不是"做不动了"，是三件事同时到位：')
para('(1) 判据已成文、可引用、带界（94 号），任何后续工作都能拿它当基准；')
para('(2) 再往下推的两条路——换族（非扭曲族）与换工具（3-下降）——都不是"再跑一天"的活，'
     '是新工程的起点，成本和性质都变了；')
para('(3) 现有数据里已经没有"跑一下就能解决"的悬案了：剩下的未决项都是量级不明的'
     '（disc>0 的 generic 常数、2-部逐曲线漂移），继续在同一网格上算，边际收益已经很低。')
para('所以这一段的正确收尾方式是把账冻结，而不是再压一轮。下面把账逐条列清。')

heading('一、建起了什么（可复用的仪表）', 1)
para('这一段真正留下的不是结论，是四件仪器。它们的作用是让后续任何一个模型都必须先过它们的关，'
     '而不是我们自己的发现。')
caption('表 1　73–94 号建立的四件仪表')
table(['编号', '内容', '数出来的规模', '性质'],
      [['87', 'C(Δ) = Ω(E^Δ)·√|Δ| = C₀·2^[8|Δ]', '四曲线全标定', '结构式（口径）'],
       ['87', 'ρ := L·√|Δ|/Ω = κ₀·2^[8|Δ]·tam·#Sha', '8908 行', '结构式（口径）'],
       ['90', 'nCv = #ell2cover = dim Sel₂', '7962 行 / 1.5 秒', '恒等式（只约束 2-部）'],
       ['89', '∏ε_p ≡ −1', '8908 / 8908', '零自由度筛选式']],
      widths=[1.4, 9.4, 4.2, 4.4], align=['c', 'l', 'c', 'c'])
para('四件里有两件是恒等式、一件是筛选式，只有 87 号那两行是真正带内容的（它们把 c 从"一个点"变成'
     '"一个 L 值"，代价是引入 2^[8|Δ] 这个台阶）。这一点必须记清楚：**仪表多，结论少。**')
para('另有 73–81 号的一组结构关系 ρ = κc²、m = u·c、deg x = h，它们是 88 号以后所有逐行计算的口径基础，'
     '本身不是结果。')

heading('二、测到了什么（三条带界的频率）', 1)
caption('表 2　94 号判据的三个数（本段唯一的可引用结论）')
table(['量', '值', '95% CI', '样本'],
      [['p_0（秩 0 层总 Sha 非平凡率）', '67.06%', '[66.09, 68.02]', '6113/9116，四曲线'],
       ['p_2（秩 2 层总 Sha 非平凡率）', '0.216%', '[0.059, 0.784]', '2/926，两曲线'],
       ['比值', '310 倍', '—', '—'],
       ['2-部（秩 0 层）', '24.71 – 30.80%', '逐曲线', '四曲线'],
       ['3-部（秩 0 层）', '24.77 – 26.35%', '逐曲线', '四曲线']],
      widths=[6.4, 3.4, 3.4, 6.2], align=['l', 'c', 'c', 'l'])
para('第五行是这一段的真正收获。**2-部只占总量级的三分之一强，3-部与之相当**——这一条把"秩 2 层 Sha 平凡"'
     '从一个能被 nCv = rank + dim Sha[2] 消化的观察，变成了一个消化不掉的观察。'
     '90 号当时之所以误判，就是只看了 2-部；92 号修正判据（阈值必须是 nCv > rank 而非 nCv ≥ 2）之后'
     '才看清这一点。')
para('配套的两个支撑数：秩 2 层 Sha = 1 占 924/926 = 99.78%；若 p_2 与 p_0 同量级（30%），'
     '926 行只出 2 例的概率是 3.6E−144。')

heading('三、走错了什么（三次同型错误）', 1)
para('这一段有三处结论被自己推翻，形状完全一样：**把一个仪器的分辨率当成了对象的结构。**')
caption('表 3　三次同型错误')
table(['轮次', '误判', '错在哪', '纠正方式'],
      [['89', 's 是 dim Sel₂ 之外的第二个量', 's 是 ellrank 的秩 2 证书，不是几何量', '90 号全量 ell2cover，判定 s 无独立含义'],
       ['89', 'ε₂ 能解释五个确定性格子', 'ε₂ 是局部根数符号，被 ∏ε_p ≡ −1 锁死', '三问三否，零自由度'],
       ['92', '26.5% 是 Sha 非平凡率', '那是 2-部，总量级是 63.9–68.0%', '按 √#Sha 分解，重算三/五部']],
      widths=[1.4, 6.2, 6.4, 6.4], align=['c', 'l', 'l', 'l'])
para('三次的共同判据只有一句：**先问这个量有没有自由度。** '
     '∏ε_p ≡ −1 在 8908/8908 行恒成立，它不给任何信息，只给一个自洽性检查；'
     's 的取值由 ellrank 的内部证书决定，不是我们测出来的几何量。'
     '这条判据今后应该前置到任何一次"某量恰好能解释现象"的兴奋之前。')
para('另有两处已撤回但未回改正文：90 号 §5（933 行读成"解码失败 + 样本被 Sha 偶筛过"）、'
     '88 号 §8 的 w∞ 猜想。这两处的数值结论不受影响，但正文口径需要在下一次动笔时改掉。')

heading('四、死路清单（已验证，勿复用）', 1)
para('以下每一条都实际跑过并失败，写在这里是为了不再付第二次成本。')
para('**基曲线与判据类**：61a1 作基曲线（a-不变量 [1,0,0,−2,1] 给 conductor 61 但 L(1) ≡ 0，'
     'w = −1、秩 1，扭后全落奇秩，两层分不开）；nCv ≥ 2 作秩 2 层的 Sha[2] 判据（秩 2 自带 2，'
     '阈值必须是 nCv > rank，否则得 933/933 全非平凡的恒等式假象）。')
para('**口径类**："t 是那个变量"、mod 8 边缘同向、归一化常数按 v₂(tam) 分两支、κ = 1、'
     'Ω(E^D) = Ω(E)/√|Δ|、L/Ω = 2c²、(0,0) 是 43a1 的 2-torsion、star_inequality 是 (M) 的原形、'
     'Sernau 用了 Iwasawa 主猜想——九条全错。')
para('**PARI 行为类**（踩过就会重复踩）：ellrank(T,2) 返回 [r, s, 0, pts]，点在第四分量；'
     'r = 2 不等于 pts 有两个点；matdet 在 #pts < r 时给的是 h(P₁) 本身（1×1 阵给伪值 8 或 31）；'
     '跨行 if 体报 syntax error；d 从更负处 d-- 永远到不了目标；ellsearch(T,200) 报 too many arguments。')

heading('五、为什么这仍是数值而不是定理', 1)
para('这一段全篇没有一条定理。原因不是方法不对，是稀缺资源不在我们这边：**机制（mechanism）全领域都缺。**')
para('数值能覆盖的是 95% 的已知地形，定理是最后 5%。我们做的是把 95% 测准、把边界画清、'
     '把每个死路钉上牌子。这不是降级，是分工——Bhargava–Shankar 那种"给定秩的平均 Sel₂ 大小"'
     '的条件化定理，我们做不了；但我们可以替它写好验收标准，这是 94 号 §7 那张清单的用途。')
para('换句话说：**我们不产出定理，我们产出定理必须通过的四道闸门。** 这句话听起来弱，'
     '但比"再跑一万行"有信息量——一万行只能让区间窄零点几个百分点，四道闸门能筛掉整类模型。')

heading('六、下一步（按性价比排序）', 1)
caption('表 4　三条后续路径')
table(['路径', '做什么', '能打死什么', '成本'],
      [['F3 先做', '3-下降在秩 2 层单测 3-部', '同时打死判据的两条腿（唯一能做到的）', '中，需新代码'],
       ['F1 次做', '第三条基曲线（61a4 / 71a1 / 79a1）', '只打"两条曲线的运气"这一条', '约半天'],
       ['F2 最后', '离开二次扭曲族，按 conductor 分层', '打到根上：是否只是扭曲族的结构', '高，换枚举工具']],
      widths=[1.8, 6.4, 7.4, 4.8], align=['c', 'l', 'l', 'c'])
para('优先级这样排的道理：F3 是唯一能同时打掉"总量级"和"3-部"两条腿的检验，'
     '而这两条腿正是 94 号判据的强度来源；F1 便宜，但它只能证明"不是这两条曲线的运气"，'
     '打不掉判据本身；F2 最致命，但工程量与"再跑一天"完全不是一个量级，属于下一段主线而不是本段收尾。')
para('如果下一段主线不定，就先做 F3。如果下一段主线是"离开扭曲族"，那 F1 可以先缓——'
     '因为 F2 一旦启动，F1 的结论会被覆盖。')

heading('七、收口', 1)
para('这一段从 RH 结案（72 号，commit 72fead10，0 axiom）转过来，二十二轮，一度连方向都是错的'
     '（89 号三节作废），最后收敛到一条带界的频率判据加三个具名反例条件。账目是清的：')
para('**建起四件仪表**（两件恒等式、一件筛选式、一件结构式）；'
     '**测到三条频率**（67.06%、0.216%、310 倍）；'
     '**推翻三次同型错误**（s、ε₂、2-部）；'
     '**钉死九条口径死路**（外加五条 PARI 行为坑）；'
     '**留下一份可引用的判据与四道验收闸门**（94 号）。')
para('这些足够支撑一次停顿。再往下的每一步都需要新工具或新族，不再是在同一套代码上加一个开关。'
     '所以答案是：**可以告一段落。**')

doc.save(OUT)
print('saved', OUT)
