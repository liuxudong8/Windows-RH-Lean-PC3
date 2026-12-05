# -*- coding: utf-8 -*-
"""生成 48 号 docx：格构造不能充当自相关"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\48_格构造不能充当自相关.docx'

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


def code(text, size=9.5):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(3)
    pf.space_after = Pt(3)
    pf.line_spacing = 1.0
    pf.first_line_indent = Pt(0)
    pf.left_indent = Pt(24)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(text)
    set_run_font(r, cn='宋体', en='Consolas', size=size)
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


def table(rows, widths=None, header=True, aligns=None, font=10.5):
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

# ================= 正文 =================
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(8)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('48 号　格构造不能充当自相关')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('hNu 的同构在配对两侧之外，正定性在整条路径上从未被假设')
set_run_font(r, cn='楷体', size=12)

para('一句话：47 号留下的最后一条未核是本轮的正题——Alpöge 的格构造能否充当自相关，从而把 Weil 正性装进这套装置。答案是不能，但理由比上一轮说的更硬也更靠里：不是“缺一个同构”，是“同构有，却在配对的两侧之外”；不是“缺阿基米德正性”，是“Hermite 度量有，正定性 PosDef 全程零引用”。有限位那一条照旧成立，而且它足够独立地把这条路封死。')

heading('1　判据与两项待核')
para('一个双线性形式 B : U × U′ → L0 要充当自相关，即成为某个 T*T 的 Gram 形式，至少要过四道：')
para('（C1）同一空间。两个槽吃同一个向量，对角元 B(y,y) 有定义。', indent=True)
para('（C2）正性。B(y,y) ≥ 0，且只在不该测的方向上取零。', indent=True)
para('（C3）逐项。对角值等于 |ĝ(ρ)|² 那种单一符号量，而不是一个整体的行列式。', indent=True)
para('（C4）锐利位。在 level 位 Lv_α 上也要成立——那里是零点信息所在。', indent=True)
para('47 号已经核了有限位：(Val)/(III.108) 是赋值语句，把 B 换成 −B 一字不改，(C2) 不成立。剩下两项待核：一，RecBridgeTied.lean 里的 hNu 是否隐含 U_α ≅ U′ 的同构；二，若有同构，它是否带来正性。本轮把两项都核了，结论是：有同构，没有正性，且同构不在配对两侧之间。')

heading('2　hNu 的全文：两个字段')
para('hNu 的类型是 HLatTie，定义在 Formalism\\LocalToGlobal\\Divisibility\\RowSideTie.lean 第 19 至 25 行，全文只有两个字段：')
code('structure HLatTie (A : HLat K) {d} (L : Submodule (𝓞 K) (Fin d → K))\n    (X : InfinitePlace K → Matrix (Fin d) (Fin d) ℂ)\n    (φ : (Fin d → K) ≃ₗ[K] A.V) : Prop where\n  lat    : A.L = L.map (φ.restrictScalars (𝓞 K))\n  metric : ∀ v x y, majAt A.b A.X v (φ x) (φ y)\n                     = majAt (Pi.basisFun K (Fin d)) X v x y')
para('两句话读它。lat 说：成员的环境格 A.L 就是坐标格 L 在 φ 下的像。metric 说：φ 是 Hermite 形式的等距——环境侧由基 A.b 与矩阵 A.X 给出的 majAt，等于坐标侧由标准基与 X 给出的 majAt。')
para('所以两点必须先说清。第一，φ 是线性同构（≃ₗ），不是单射也不是嵌入，是双向的。上一轮我说“没有同构”，这句错了。第二，metric 是等距等式，两边同号；它保号不产号，正负号由 X 自己决定。')
para('还要订一处：上一轮说 hNu 只在 RecBridgeTied.lean 第 144 行以 (P.hNu u).lat 出现，故只用 lat。那一处确实只用 lat，但同一包在 RecBridge.lean 第 218 行用 hNu.metric 去取 frame 单位，第 224 行把 hNu.metric 与 hRR.metric 并起来用。metric 不是摆设。')

heading('3　同构存在，但不在配对两侧之间')
para('RecBridge.lean 第 183 行的类型把两个 HLatTie 并排写出，这是本轮最关键的一行：')
code('hNu : HLatTie (D.div.Nu u) (NuC (wU u)) (Dc.Xc (wU u))          eNu\nhRR : HLatTie D.div.RR      P.cols.RR    P.cols.XE            eRR')
para('两个独立的坐标模型，各自带一个同构：')
formula('eNu : K^{d₁} ≃ Nu.V　（U_α 侧）　　eRR : K^{d₂} ≃ RR.V　（U′ 侧）', size=11)
para('要得到 U_α ≅ U′，需要两件事：d₁ = d₂，且两个 Hermite 矩阵在某个基下相配。这两条在源稿和 Divisibility 目录里都没有陈述。所以 hNu 给出的同构，两端分别是坐标空间与本侧的环境空间；它把“成员侧”描述清楚了，没有跨到配对的对侧。')
caption('表 1　两个坐标模型的并置')
table([
    ('项', 'hNu（成员侧）', 'hRR（对侧）'),
    ('HLat', 'D.div.Nu u', 'D.div.RR'),
    ('坐标格', 'NuC (wU u)', 'P.cols.RR'),
    ('Hermite 矩阵', 'Dc.Xc (wU u)', 'P.cols.XE'),
    ('同构', 'eNu : K^{d₁} ≃ Nu.V', 'eRR : K^{d₂} ≃ RR.V'),
    ('连到对侧', '无', '无'),
], widths=[3.2, 6.6, 6.0], aligns=[C, L, L])
para('顺带把 (C4) 也钉一下：即便 d₁ = d₂ 成立，跨侧等距成立，得到的也只是 U_α ≅ U′ 的极化；极化让对偶配对变成同一个空间上的二次型，但不给符号。符号要靠下一条。', before=4)

heading('4　正性的真实位置：PosAt 从未被假设')
para('上一轮我说“没有阿基米德正性”，这句也要改。正性的部件是有的，只是没被用。')
para('非退化在 HLatOps.lean 第 16 行：')
code('def FrameOK (A : HLat K) : Prop := ∀ v, IsUnit (A.X v).det')
para('IsUnit 在 ℂ 里就是非零。所以 FrameOK 只保证 det X ≠ 0，即形式非退化，对符号一无所知——正定的行列式与非负定的行列式都通过。')
para('正定是另一条，单独定义在 HLatOps.lean 第 45 至 47 行：')
code('def PosAt (b) (H) : Prop := ∀ v, (gramOf b (H v)).PosDef')
para('normAt 的写法也印证这一点：')
code('normAt (ofFormB b L H).b (ofFormB b L H).X v x = Real.sqrt (H v x x).re')
para('取实部再开方，只有在 PosAt 成立时这个数才真是范数；否则 x ↦ sqrt(Re B(x,x)) 可以是虚的、可以是负的、可以对非零向量为零。')
para('而 PosAt 在整个 Formalism\\LocalToGlobal\\Divisibility 目录里零次出现——hNu 所在的这一族文件，连一次都没有引用它。这就把 (C2) 的口径改准了：不是这套装置没有度量，是它从未假设度量正定；它需要的是非退化，而正定性从来没有进入假设清单。')

heading('5　有限位的见证：(Val) 与 (Lat) 同时成立，形式仍不定')
para('有限位这一半不依赖上面的结构讨论，它自己就能独立封死。取 p = 5、e_w = 1、sg_α(w) = 3，在 Λdiv = Z_p² 上放双曲形式')
formula('B(y, y′) = 125 · (y₁y₁′ − y₂y₂′)，　Gen_w = {e₁, e₂}', size=11)
para('逐项代进 (III.108)：y ∈ Λdiv、y′ ∈ Gen_w，要求“为 0 或 v_w ≥ 3”。')
caption('表 2　(Val) 的逐项检查')
table([
    ('y', 'y′', 'B(y, y′)', 'v₅', '满足'),
    ('(1, 0)', '(1, 0)', '125', '3', '是'),
    ('(1, 0)', '(0, 1)', '0', '∞', '是'),
    ('(0, 1)', '(1, 0)', '0', '∞', '是'),
    ('(0, 1)', '(0, 1)', '−125', '3', '是'),
], widths=[3.2, 3.2, 4.0, 3.2, 3.0], aligns=[C, C, R, C, C])
para('四项全过。(Lat)/(III.109) 也过：取 Λsrc = Λdiv，指数为 1，対数指数 0，右端 rk*·e_w·τ + io = 0，0 ≤ 0 成立。可是这个形式', before=4)
formula('B(e₂, e₂) = −125 < 0，　B(e₁ ± e₂, e₁ ± e₂) = 0', size=11)
para('对角出现负值，且有非零的各向同性向量。非半正定，因此不可能是任何 T*T 的 Gram 形式。')
para('这个见证的要害不在数值，在不变性：把 B 换成 −B，(Val) 四项照样全过，(Lat) 一字不改。所以 (Val) 对符号是盲的，这不是这个例子的缺陷，是赋值语句的语法。非阿基米德的 v_w 看不见符号；而正性要的是阿基米德的 ≥ 0。两者之间没有桥，除非另加一条正性假设——而第 4 节已证，那条假设全程不存在。')

heading('6　决定性的那一条：(C3)')
para('即便把 (C1)(C2)(C4) 全部补齐——假设 d₁ = d₂、假设跨侧等距、假设 PosAt——仍然不够，因为对象错了。')
para('metric 是 V 上的 Hermite 形式，dim V = d，d 是成员的格秩。它度量的是格向量之间的夹角与长度。而 Weil 正性要的是')
formula('ĥ(ρ) = |ĝ(ρ)|² ≥ 0，　对每个零点 ρ 单独成立', size=11)
para('左边是测试函数的 Fourier 变换在一个无穷集合上的取值，右边是同一个 ĝ 的自乘。前者住在测试函数空间（无穷维，且随高度增长），后者是逐点的。一个 d 维的 Hermite 形式给不出逐点非负的 |ĝ(ρ)|²——它的秩是 d，零点个数随高度是无界的。')
para('这不是量的差别，是同一个词（“正性”）在两个不同对象上的差别。Weil 的正性作用在测试函数上；HLatTie 的 metric 作用在格向量上。把后者当后者，是把尺子当秤用。')
para('而这一条正好接回 47 号：真正能用的平方化是自相关 h = g ⋆ g̃，它给 ĥ(ρ) = |ĝ(ρ)|²，逐项非负。那需要的是一个把 g 与 g̃ 装进同一个槽的构造，也就是极化作用在测试函数空间上，不是作用在格上。')

heading('7　判词、订正与未核')
para('判词三句。')
para('一，hNu 含同构，但两端是 K^d 与本侧环境空间；配对两侧（Nu.V 与 RR.V）之间没有 d₁ = d₂ 的连接，也没有跨侧等距。所以 U_α ≅ U′ 不成立。', indent=True)
para('二，正性不是“缺度量”，是“缺 PosDef”：FrameOK 只给 det ≠ 0，PosAt 在整条 Divisibility 路径上零引用。metric 是等距，保号不产号。', indent=True)
para('三，即便补齐前两条，(C3) 仍独立封死：d 维 Hermite 形式给不出 |ĝ(ρ)|² 的逐项非负。加上有限位那条见证，(Val) 对符号本来就盲。四条里任意两条成立，结论就是不能。', indent=True)
caption('表 3　四条判据的最终状态')
table([
    ('判据', '上一轮口径', '本轮核实', '裁定'),
    ('C1 同一空间', '无同构', '有两处同构，各在本侧；d₁ = d₂ 未证', '不成立，理由改写'),
    ('C2 正性', '无阿基米德正性', '有 Hermite 度量；PosDef 未假设', '不成立，理由改写'),
    ('C3 逐项', '—', 'd 维形式 vs 逐点 |ĝ(ρ)|²', '成立，且决定性'),
    ('C4 锐利位', '(Lat) 在 Lv_α 位哑', '未动', '成立'),
], widths=[3.2, 4.2, 6.4, 4.0], aligns=[C, L, L, L], font=9.5)
para('订正三处，逐条记下，不删旧文。', before=4)
caption('表 4　本轮订正')
table([
    ('上一轮说法', '订正'),
    ('hNu 只在 RecBridgeTied:144 用 .lat，故只用 lat',
     '该处确只用 lat；但 RecBridge.lean:218 用 hNu.metric，:224 两处 metric 并用'),
    ('hNu 不含同构',
     '含：φ : K^d ≃ A.V 是线性同构，lat 把成员格写成坐标格的像'),
    ('没有阿基米德正性',
     '有 Hermite 度量（metric）与非退化（FrameOK）；缺的是 PosDef，PosAt 零引用'),
], widths=[7.0, 10.4], aligns=[L, L], font=10)
para('未核三项，明确标出。', before=4)
para('一，d₁ = d₂ 与跨侧等距的搜索只扫了 Divisibility 一个目录，未穷尽；Nu 与 RR 的 HLat 结构定义（D7、DivX）没有读。若那里藏着跨侧等距，(C1) 要再降一档，但 (C2)(C3) 仍各自独立。', indent=True)
para('二，PosAt 零引用的结论限于 Divisibility 目录；Formalism 全树下 18273 个文件未扫遍，别处若用 PosAt 与本路径无关。', indent=True)
para('三，见证只在 p = 5、sg = 3、二维这一组参数上做过；一般 p、一般维数是否都能造出同时满足 (Val)(Lat) 的不定形式，未做。按 (Val) 的语法，(C2) 的不成立与参数无关，但这一条仍是推断而非证明。', indent=True)
para('支撑材料：_probe_48_autocorr.py（见证探针）、_probe_48_autocorr.json（原始数据）。Lean 侧定位：RowSideTie.lean:19–25、HLatOps.lean:16 与 45–47、RecBridge.lean:183/197/218/224、RecBridgeTied.lean:144。')

doc.save(OUT)
print('saved', OUT)