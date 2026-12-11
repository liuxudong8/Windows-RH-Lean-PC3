# -*- coding: utf-8 -*-
"""89 号构建：ε₂ 不是那个变量"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\91_933行不是失败是秩2.docx'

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




# ===== 正文 =====

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(2)
r = p.add_run('91 号：那 933 行不是失败，是秩 2')
set_run_font(r, '黑体', 18, True)
p2 = doc.add_paragraph()
p2.paragraph_format.space_after = Pt(14)
r = p2.add_run('秩 2 层第一次被解码：786 行全部整平方，784 行 #Sha = 1')
set_run_font(r, '宋体', 11.5, False, RGBColor(0x55, 0x55, 0x55))

heading('一、提要', 1)
para('上一轮的最后一条待办是"补那 933 行的解码，提高项数重跑"。这条要求的前提是错的，先把错在哪说清楚：'
     '**提高项数不会有任何变化**，因为那 933 行的 L(1) 不是"算不准"，而是**恒等于 0**。'
     '_mk88.py 第 15 行有分支 if(abs(L)<1e-20, print(d,"|0|0|0|L0"), ...)，'
     '它们正是被这条分支筛出来的行；60 位精度复核得 L(1) ≈ −2.49E−80、消没阶 2、L\'\'(1) = 9.33 ≠ 0。'
     '秩 0 的 BSD 公式对它们不适用，加到 200 位也只是把 0 算得更精确。')
para('正确的补法是换公式。秩 2 的 BSD 首项是')
formula('L\'\'(1) / 2 = Ω(E) · Reg(E) · tam(E) · #Sha(E) / |E(Q)_tors|²')
para('三曲线的扭曲线全部无挠（90 号已实测 tors 全 1、ε∞ 三曲线一致为 −1），所以 tors = 1，'
     '剩下的唯一障碍是 Reg——而 Reg 需要两个独立生成元。这就是这 933 行"卡住"的真实原因，'
     '不是精度，是**要给出点**。')
para('本轮把这条路走通了：**786 行拿到齐备生成元，全部解出精确整平方**，其中 784 行 #Sha = 1；'
     '并且唯一一行 nCv = 4（37, d = −15611）由两条完全独立的路线同时给出 #Sha = 4——'
     '**这是 nCv = rank + dim Sha[2] 第一次得到非循环的双向验证**。')

heading('二、933 行是什么：解析秩 2 层', 1)
para('全量普查（_c91_all.res，933 行逐行 lfunorderzero）结果是干净的：933/933 的消没阶等于 2，'
     '**没有一行是 4 阶**。首轮 20 进程并行时 311 行因同时扩栈被 OOM 中断（stderr 未留存，被误当成失败），'
     '改用 6 进程 + 精度 40 重跑 311 行全部成功，合并后无一例外。')
doc.add_page_break()
para('于是整个 8908 行的解析秩分布只有两个取值：')
table(['解析秩 L(1) 的消没阶', '行数', '占比', '对该层可用的公式'],
      [['0（L(1) ≠ 0）', '7962', '89.4%', 'L(1) = Ω · tam · #Sha / tors²'],
       ['2（L(1) = 0, L\'\'(1) ≠ 0）', '933', '10.5%', 'L\'\'(1)/2 = Ω · Reg · tam · #Sha / tors²'],
       ['1 或 ≥3', '0', '—', '被 w = +1 与"秩奇则 L 零点奇重"共同排除']],
      widths=[7, 3, 3, 6], align=['l', 'c', 'c', 'l'])
para('注意最后一行：这条族里**秩只取偶数**，因为 w(E^Δ) = w(E)·χ_Δ(−N) 恒为 +1（89 号已实测 ε∞ ≡ −1），'
     '而秩奇时 L 在 s = 1 的零点必为奇重，与 w = +1 矛盾。所以"秩 1 层"这一档在本族里根本不存在，'
     '秩 2 层就是唯一的"高秩层"。')
para('**由此 90 号 §5 整段撤回。** 那里的读法是"933 行是解码失败且全落在 nCv ≥ 2，非随机，说明样本被 Sha 偶筛过，'
     'P(奇) 从 65.8% 抬到 73.5%，偏差 7.7 点"。现在看这个推论的三步全是错的：'
     '(1) 不是失败，是 L(1) = 0 的正确过滤；(2) 秩 2 迫使 dim Sel₂ ≥ 2，nCv ≥ 2 是**必然**，与 Sha 奇偶无关；'
     '(3) 分母本来就该是秩 0 的 7962 行，P(奇) = 5855/7962 = 73.5% **无偏**，没有任何筛选偏差需要解释。')

heading('三、秩 2 解码的可解条件', 1)
para('PARI 的 ellrank 返回四分量，这一点上一轮踩过坑、本轮定死：')
formula('ellrank(T, 2) = [ r, s, ?, pts ]，点在第四个分量，第 3 分量恒为 0')
para('其中 r 是秩的下界（由找点与 2-下降共同给出）、s 是上界。r = s = 2 就说明秩被证明为 2。'
     '但 **r = 2 不等于 pts 有两个点**——2-下降可以在只吐出一个有理点时就把秩钉到 2。'
     '这时若拿 1×1 的高度阵当 Reg，matdet 返回的其实是 h(P₁) 本身，'
     '解出来的"m"是伪值（本轮实测有一行给 8，一行给 31，都是这么来的）。所以判据必须是')
formula('#pts = r 才可解；#pts < r 一律记为不可解，不记 m')
para('可解行按 sha = L\'\'(1)/(2 · Ω · Reg · tam) 求值，再取 m = round(√sha) 并检查残差 sha − m²。'
     '若 sha 给 1/9、1/4 这类值，说明 ellrank 的点是**子格**：Reg_found = k² · Reg_true，'
     'sha_pred = #Sha / k²，指数 k 由此反推得出，**这仍然是可用信息**，不是失败。')

heading('四、全量结果', 1)
para('933 行、8 进程、墙钟 549 秒（单行 420 秒超时，无一行触发）。按 ellrank 的输出分组：')
table(['ellrank 结果', '行数', '含义', '是否可解'],
      [['r = 2, s = 2, #pts = 2', '786', '秩 2 且生成元齐备', '可解'],
       ['r = 2, s = 2, #pts = 1', '134', '秩 2 已证，但只给出 1 个点', '不可解（缺生成元）'],
       ['r = 0, s = 2', '13', '2-下降太弱，秩都没证出来', '不可解（秩未定）']],
      widths=[7, 3, 7, 4], align=['l', 'c', 'l', 'l'])
para('134 行"只给一个点"与 13 行"秩都没证出"都不是随机分布，而是**算力边界**：'
     '786 行的 |d| 中位数是 8477，134 行是 14593，越靠 |Δ| 大的尾巴越容易只给部分生成元。'
     '这层限制可以用二阶 2-下降或四次下降突破，但那是另一件事，与公式无关。')
caption('表 1　786 个可解行的解码结果')
table(['sha 的实测值', '行数', '残差', '对 #Sha 的解释'],
      [['1', '779', '≤ 1E−55', '#Sha = 1（生成元即基，k = 1）'],
       ['1/9', '5', '恰好 1/9', '#Sha = 1，k = 3 子格'],
       ['4', '1', '4E−57', '#Sha = 4 = (Z/2)²'],
       ['9', '1', '−1E−56', '#Sha = 9 = (Z/3)²（待核）']],
      widths=[4, 2.5, 4, 7.5], align=['c', 'c', 'c', 'l'])
para('合计：**786 行全部给整平方，零例外**；其中 #Sha = 1 的 784 行（99.75%），'
     '非平凡 Sha 只有 2 行（0.25%）。残差量级 1E−56 意味着这不是"接近整数"，'
     '而是在 50 位精度下**精确**命中。')

heading('五、唯一那个 nCv = 4 的行，两法对上了', 1)
para('这是本轮最硬的一条。90 号全量 ell2cover 只吐出一个 nCv = 4 的行：**37a1 扭 d = −15611**。'
     '本轮秩 2 解码在同一行给出 sha = 4.000000（残差 3.8E−57），即 #Sha = 4。')
para('两条路线的输入完全不重叠：一条只吃 T 的 2-Selmer（ell2cover，5 毫秒，不碰 L 值、不碰高度对）；'
     '另一条只吃 L\'\'(1)、实周期、Tamagawa 数与两个生成元的高度阵（不碰 Selmer）。'
     '它们在同一行给出同一个"4"。这不是巧合能解释的：')
formula('nCv = dim Sel₂ = rank + dim Sha[2] ⟹ 2 + 2 = 4；BSD ⟹ #Sha = 4 ⟹ dim Sha[2] = 2')
para('所以 90 号里那条 7962/7962 的经验等式"nCv ≥ 2 ⟺ #Sha 偶"，在这一行由**独立的解析路线**背书，'
     '第一次不再是"逐行统计上成立"而是"单点上被另一种方法算出同一个数"。'
     '同时也把 90 号 §7 里"唯一 nCv = 4 行是 dim Sha[2] = 4 的标本"改正为：该行是秩 2、dim Sel₂ = 4、Sha[2] = 2。')
caption('表 2　交叉验证行与代表样本')
table(['曲线', 'd', 'nCv', '#Sha（秩 2 BSD）', '说明'],
      [['37a1', '−15611', '4', '4', '两法一致：Sha[2] = (Z/2)²'],
       ['37a1', '−20551', '2', '9', 'nCv 只见 2-部，Sha[3] 候选'],
       ['37a1', '−1919', '2', '1', '三点全对，残差 E−60 量级'],
       ['43a1', '−1919', '2', '1', '同上'],
       ['43a1', '−9955', '2', '1', 'tam = 8，Reg = 881.97'],
       ['89a1', '−2927', '2', '—', 'ellrank 只吐 1 点，不可解']],
      widths=[3, 4, 2.5, 5, 7], align=['c', 'c', 'c', 'c', 'l'])
para('表 2 里 37a1 / d = −20551 这一行值得单列。它给 #Sha = 9，而 nCv = 2。'
     '初看像矛盾，实际正好是**反证 nCv 只看得见 2-部**：dim Sha[2] = 0（所以 nCv = 2 + 0 = 2），'
     '而 Sha[3] 可以是 (Z/3)²，总阶 9。局部数据也核过：bad primes 只有 37 与 20551，'
     'c₃₇ = 1、c₂₀₅₅₁ = 4，tam = 4，没有漏乘因子。所以 9 不是 tam 的账。'
     '若这一行站得住，本族里就存在 Sha[3] ≠ 0 的秩 2 扭曲线——这是可以拿 3-下降单独去撞的一个靶子。')

heading('六、结构发现：Sha 的非平凡性几乎全在秩 0 层', 1)
para('把两层的非平凡率并排放，差距大到不像同一个族：')
caption('表 3　两个秩层里 Sha 的非平凡率')
table(['层', '可解行数', '非平凡 Sha 行数', '非平凡率'],
      [['秩 0（L(1) ≠ 0）', '7962', '2107', '26.5%'],
       ['秩 2（L(1) = 0）', '786', '2', '0.25%']],
      widths=[6, 4, 5, 3], align=['l', 'c', 'c', 'c'])
para('秩 0 层的 2107 行是"nCv ≥ 2、v₂(#Sha) ∈ {2,4,6,8}"那批（90 号），'
     '秩 2 层是本轮新解出来的。相差 **106 倍**。')
para('这个不对称值得记一笔，但**不要急着给它因果解释**。'
     '最朴素的可能性是：秩 2 的扭曲线本来就"更一般"，点更多、L 首项更大，'
     'Sha 作为"局部-整体障碍"的残余自然更小；但也可以反过来讲——'
     'Sha 偶需要 2-Selmer 富余，而秩 2 已经把那部分富余用掉了（Sel₂ 从 2 抬到 2+2 需要额外的 2-覆盖）。'
     '这两种说法在本轮数据上都不可区分，因为 786 行只覆盖三条曲线，秩 2 层的 3 个曲线各 260 行左右，'
     '**样本不独立**（同一个 Δ 网格、同一个基曲线）。在下结论前至少要换一个基曲线看 0.25% 这个数稳不稳。')

heading('七、边界与未解', 1)
para('1. **134 行缺第二个生成元**：秩已证为 2，但 ellrank 只吐一个点，无法组 2×2 高阵。'
     '要么加 effort 重跑（可能仍然不给），要么用二阶 2-下降 / 四次下降自行构造。前者便宜，后者贵。')
para('2. **13 行秩都没证出**（r = 0, s = 2）：这些行解析秩已知是 2，但 2-下降太弱。'
     '它们集中在 |Δ| 最大的尾部，属于预期内的算力边界。')
para('3. **37a1 / d = −20551 的 #Sha = 9 未独立确认**：解析侧给 9.000000，局部因子核过无误，'
     '但"9 是不是真 (Z/3)²"要 3-下降或 3-Selmer 才能定，本轮没做。')
para('4. **五行的 k = 3 子格判读**依赖"残差恰好 1/9"这个巧合前提。1/9 的残差在本轮只有这 5 行出现，'
     '形态极干净（0.111111111111...），但我没有独立验证 Reg_true = Reg_found / 9——'
     '严格的做法是把这 5 行单独跑一次更大 effort 的 ellrank，看点集能否填满整个格。')
para('5. **秩 2 层无法覆盖全族**：786/933 = 84.3% 可解，剩余 15.7% 的解码不是公式问题，是找点问题。'
     '这意味着"秩 2 层 Sha 全平凡"这句话目前只能说成 786 行里 784 行，不能推及 933 行。')

heading('八、下一步', 1)
para('本轮之后，"933 行解码失败"这个说法作废，剩下的缺口可以量化成一句话：'
     '**要把 134 + 13 = 147 行的生成元补齐，才能把秩 2 层从 84.3% 推到 100%**。')
para('按成本排序，下一轮该做的三件事：')
para('(1) 换基曲线。取一条 h 更大、Sha 更富的曲线（61a1 或 67a1），'
     '在同样的 |Δ| 网格上跑秩 2 层解码，看 0.25% 这个非平凡率是不是曲线无关。**这是最便宜也最有信息量的一步**，'
     '因为它直接检验 §6 那个 106 倍不对称是不是本族特有的假象。')
para('(2) 补 147 行。先加 effort 试，能补多少算多少；补不动的再上二阶下降。')
para('(3) 拿 37a1 / −20551 去撞 3-下降，把 #Sha = 9 从"解析侧暗示"做成"两侧同数"。'
     '若成了，本族就有两个非平凡 Sha 的独立标本（2-部一个、3-部一个），'
     '而 nCv 只对 2-部敏感这一点也就变成了两条腿的结论。')

heading('九、留档', 1)
para('本轮新增与改动的落盘文件，便于复核与重跑：')
para('_c92_all.res —— 933 行秩 2 解码主表，每行 "曲线|d|r|s|#pts|tam|m|残差"；'
     '_c92r_<曲线>_<|d|>.gp/.out/.err —— 逐行脚本与原始输出（933 组）；'
     '_mk92c.py —— 全量驱动（8 进程、单行 420 秒超时、增量 flush）；'
     '_stat92.py / _stat92b.py —— 分组统计与 nCv 交叉核对。')
para('_probe92a~92e.gp 保留了本轮踩过的四个坑的可复现最小例：'
     '多行 for 在 gp 里会报语法错、ellrank 的点在第 4 分量、#pts < r 时 matdet 是伪 Reg、'
     '以及 37a1 / −20551 的局部因子明细（c₃₇ = 1、c₂₀₅₅₁ = 4、tam = 4）。')
para('91 号与 89、90 号的口径差异只有一处：89、90 号按 s 或 nCv 分层，本号按**解析秩**分层。'
     '三层之间的关系是：解析秩 → 该层可用的 BSD 公式 → 可解行上给出 #Sha，'
     '而 nCv 只在可解行上与之交叉。这条链条以后引号数时必须连公式一起引，不能单引某一层的百分比。')

doc.save(OUT)
print('saved', OUT)


