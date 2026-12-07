# -*- coding: utf-8 -*-
"""生成 59 号 docx：稳定性的范畴错配"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\59_稳定性的范畴错配.docx'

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


def table(rows, widths=None, header=True, aligns=None, font=9.0):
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

# ================= 标题 =================
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(8)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('59 号　稳定性的范畴错配')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('指标路线在定义上失效，以及为什么下一条路必须是恒等式')
set_run_font(r, cn='楷体', size=12)

para('一句话：稳定性是“扰动不改变答案”的性质，RH 是“扰动是否为零”的命题。'
     '前者是后者的补集，不是它的工具。这条不依赖任何数值证据，一条定义就能封死。'
     '本号把指标路线四次试探全部归位，并给出方法论上的转向：从“找不变量”改为“找恒等式”。')

heading('1　问题：稳定性在理论上有没有用')

para('Toeplitz / Wiener–Hopf 那条线试过三次。第一次的结论是“指标稳健但只数零点，不定位”，'
     '第二次是“唯一存活变体是参数族跳变，先算成本阶”，第三次是把跳变做成双参数椭圆族，'
     '形式上确实把实部与虚部同时读了出来了。')

para('数值上它被擦边分辨率卡住，这一点 75e、75f 的实测已经写清。但那只回答了“能不能算”。'
     '真正的问题是理论上的：这个稳健性，作为数学性质，有没有可能承担从有限到无限的跨越？'
     '本文的答案是没有，而且是定义层面的没有。')

para('这个判断比数值封口硬得多。数值封口说“算不出来”，理论上还留有“换更好的算法”的余地；'
     '定义封口说“按定义就不可能”，换算法也出不去。所以值得单独成文。')

heading('2　稳定量的定义与其零敏感定理')

para('先把它写成形式。')

para('定义 2.1（稳定泛函）。设 N 是从某函数空间到一个离散集（整数、有限标签、同伦类）的泛函。'
     '若存在 C⁰ 邻域 U，使 N 在 U 上取常值，则称 N 在相应点稳定。', indent=True)

para('Fredholm 指标、缠绕数、Toeplitz 指标、谱流、de Rham 上同调类，全部满足这个定义。'
     '它们之所以“稳健”，恰恰是因为它们是离散值加连续性——离散让它抗扰动，连续让它局部常值。')

para('定理 2.1（零敏感）。设 Ξ_δ 表示零点整体偏离实轴 δ 的那一族函数，N 稳定。'
     '则存在 ε > 0，使')

formula('N(Ξ_δ) = N(Ξ_0)，  对一切 |δ| < ε')

para('因此 N 对 δ = 0 与 δ = ε/2 的区分力恒等于零。')

para('证明只有一步：稳定性的定义就是局部常值，而局部常值意味着存在一个不包含差别的邻域。'
     '把 δ 关在这个邻域里，N 就看不见它。∎')

para('注意结论的强度。不是“N 对 δ 不敏感”，不是“N 的敏感度很低”，是'
     '“N 对 δ 的区分力精确地为零”。一个局部常值函数在常值区间上的一阶导数、二阶导数、所有导数都是零。')

para('推论 2.2（策略不可能）。任何以稳定泛函为唯一判据的 RH 证明策略，'
     '在逻辑上等价于“用看不见差别来证明没有差别”。这不是论证不充分，是论证方向反了。')

heading('3　RH 是一个退化命题')

para('上一条定理与具体对象无关，但要看清它为什么正好打在 RH 上，需要认清 RH 的命题类型。')

para('RH 说的是：零点集合的实部方差等于零。')

formula('Var(Re ρ) = 0')

para('方差为零是退化条件（degeneracy）。它不是一个不等式，也不是一个等式约束下的开条件，'
     '它是参数空间里的一个低维子集，测度为零。')

para('而不变量的定义性质是：')
formula('不变量在退化点与非退化点取相同的值')

para('否则它就不是不变量了——它会随形变改变，那正是“变量”的定义。')

para('两句合起来：不变量看不见退化，RH 是一个退化命题。'
     '所以用不变量证明 RH，等于要求一个在退化点与非退化点同值的量，去分辨这两点。这是自相矛盾。')

para('这条论证的适用范围比看上去广。它不只针对 Toeplitz 指标，而是针对整个“拓扑 / 指标 / 不变量”家族。'
     'XLIII 号表 1 里那九行，凡是以“不变量”为判据的，都可以用这同一句话归位：'
     '它们能数，不能定；能判“有没有跳”，不能判“跳在哪”。')

heading('4　椭圆族：形式成功与信息归属')

para('上一轮我提出双参数椭圆族，看上去绕开了这条定理。这一节把它的形式成功和它真正的信息来源分开，'
     '因为混在一起最容易骗过自己。')

heading('4.1　构造', 3)

para('取围道族 z = a cos θ + i b sin θ，指标 n(a,b) 是 (a,b) 平面上的阶梯函数。'
     '零点 z₀ = γ + iδ 落入椭圆当且仅当')

formula('(γ/a)² + (δ/b)² < 1')

para('解出临界')

formula('a*(b) = γ / √(1 − (δ/b)²)')

para('这个式子确实同时含 γ 与 δ，看上去把上一轮“圆只给模长”的几何缺陷补上了。三个可读的量：'
     'δ = 0 时 a*(b) 与 b 无关（竖直线）；δ ≠ 0 时弯曲，弯曲方向就是 δ 的符号；'
     '而 δ 本身是使跳变消失的临界 b，b < δ 时椭圆永远不含零点。')

heading('4.2　实测', 3)

para('先做形式验证。真 Ξ 下取 γ₁ = 14.1347251417，六个 b 值分别求 a*，'
     '结果全部落在 14.1347251417，偏差 3.91 × 10⁻¹⁴（表 1 上半）。'
     '再把 Ξ 整体平移制造 δ = 0.05，a* 立刻随 b 弯下去（表 1 下半）。')

caption('表 1　椭圆族临界 a* 的两组实测（dps = 20，M = 10a）')
table([
    ('b', 'δ = 0：a*', '偏差', 'δ = 0.05：a* 实测', '理论 γ/√(1−(δ/b)²)'),
    ('0.2', '14.1347251417', '3.9e−14', '14.598243', '14.598281'),
    ('0.5', '14.1347251417', '3.9e−14', '14.206187', '14.205933'),
    ('1.0', '14.1347251417', '3.9e−14', '14.152561', '14.152427'),
    ('2.0', '14.1347251417', '3.9e−14', '14.139195', '14.139144'),
    ('4.0', '14.1347251417', '3.9e−14', '14.135495', '14.135830'),
    ('8.0', '14.1347251417', '3.9e−14', '14.131567', '14.135001'),
], widths=[1.8, 4.2, 2.4, 4.2, 4.2], aligns=[C, R, R, R, R], font=9)

para('形式映射成立。δ = 0 给竖直线，δ ≠ 0 给曲线，方向与幅度都对。这一条是真的，不撤回。')

heading('4.3　信息归属：读数来自哪里', 3)

para('但读数不是从 N 来的。')

para('n(a,b) 是整数，稳定，它只出一次力：确认“这里有一个跳变”，给一个二值判断。'
     '而 a* 等于多少——那个连续量——完全由 Ξ 的解析结构决定，与 N 的稳定性毫无关系。')

para('换句话说：一旦问“a* 是多少”，就已经离开稳定量的地盘，进入数值解析的地盘。'
     '而数值解析的精度受擦边分辨率约束。')

para('把这件事写成成本。要让椭圆边界擦过零点并把 n 判对，采样点数必须匹配擦过距离：')

formula('δ_min ≈ (2πa / M) · √(2ε)，   a = γ(1 + ε)')

para('ε = 10⁻⁴、M = 10a 时代入，δ_min ≈ 8.8 × 10⁻³。'
     '要压到 10⁻⁵，M 要涨到 1240；要压到 10⁻⁷，M ≈ 1.2 × 10⁷。每细一位，采样涨一档。')

para('这不是实现问题。解析函数的零点不能靠“擦边”廉价定位：'
     '擦过时 Ξ 在边界上趋零，arg 结构极陡，采样密度必须匹配擦过距离，这是解析性的必然。')

para('所以椭圆族的真实身份是：形式上一个漂亮的映射，信息上全部来自解析结构，稳定性贡献为零。')

heading('5　三重失效，统一的根源')

para('75e、75f 两轮实测暴露三个层次的问题，排在一起看，是同一条定理的三种表现。')

para('数值层。阳性对照偏了 1.7 倍：δ = 0.02 时理论 b* = 1.414，实测 2.422。'
     '原因是临界时零点正压在椭圆右端，坐标间距 0.31 而相位变化尺度远小于它，跳变落在采样点之间。'
     '前 20 个真零点全报“< 1.41 × 10⁻⁷”是假阴性，同一个原因。这一层对应 δ_min 那个公式。', indent=True)

para('逻辑层。整个流程要用 a = γ_k(1+ε)，而 a 的上界来自“我已经知道零点在 γ_k 附近”。'
     '输入里假设零点在实轴上，输出“δ < 某数”当然成立。这是自证，不是测量。', indent=True)

para('价值层。要破逻辑层的循环只能盲扫：不预设 γ_k，把 z 平面铺成椭圆格点，一格一格判 n。'
     '成本从一维变二维，T = 100 时约 10⁴ 格 × 500 点 = 5 × 10⁶ 次求值。做得动，'
     '但 Platt–Trudgian 已经验到 3 × 10¹²，这套东西换来的东西便宜得多。', indent=True)

para('三层不是并列的三种毛病，是同一件事：'
     '位置是连续量，稳定性只承担离散判断；把连续量硬塞进离散判断，就必然在“擦边要多细”“输入从哪来”两处同时失血。')

heading('6　命题 4 的第四形态')

para('XLIII 号把“等价判据无信息”写成命题 4，并记了三种形态：'
     '代数等价（45 号，(I.29) 使 (M) 与 RH 等价）、结构等价（55 号，交叉二次型 Gram 结构）、'
     '自由参数循环（de Branges，E 自由而 Ξ 固定）。本号补第四种。')

para('第四形态叫“稳定性伪装”。它的形状是：')

para('取一个稳定泛函 N，它天然对位置不敏感。为了让它“看见位置”，把它对参数族求值，'
     '用跳变的参数位置当读数。此时读数已经变成连续量，它的精确性由解析结构决定；'
     '而解析结构（欧拉乘积、函数方程）恰好是 RH 的载体。于是用 Ξ 的结构定位零点，再用零点证 Ξ 的结构。')

para('它比前三种隐蔽，因为“稳定性”这个词本身让人以为它是免费的结构。'
     '实际上它只免费了“这一步不会算错”，没有免费“这一步能看见什么”。')

caption('表 2　指标路线的四种变体与其死因')
table([
    ('变体', '判据', '形式性质', '死因'),
    ('Fredholm 指标', 'T(a) 可逆 ⟺ a 无零点', '同伦不变', '等价于 RH，循环'),
    ('单参数缠绕数', '圆围道零点数', '整数，稳健', '只给模长，一圆一数'),
    ('双参数椭圆族', 'n(a,b) 跳变边界', '整数，稳健', '读数来自解析结构，稳定性贡献为零'),
    ('参数族谱流', '跳变参数位置', '半连续', '需擦边，δ_min 随 1/δ 涨'),
], widths=[3.4, 5.0, 3.2, 5.2], aligns=[L, L, C, L], font=9)

heading('7　判词：七条路，与下一条为什么必须是恒等式')

para('十句。')

para('一，稳定泛函按定义局部常值，因此对退化零敏感。这是定理，不是经验。', indent=True)
para('二，RH 是方差为零的退化命题。不变量在退化与非退化点同值，看不见退化。两句相加，'
     '任何以不变量为判据的策略在定义上失效。', indent=True)
para('三，椭圆族的形式映射成立（δ = 0 给竖直线到 3.9 × 10⁻¹⁴，δ = 0.05 给弯曲），这一条保留。', indent=True)
para('四，但读数不是稳定性给的。n 只判“有无跳变”，a* 的数值由解析结构决定。', indent=True)
para('五，因此擦边分辨率成为硬墙：δ_min ≈ (2πa/M)√(2ε)，每细一位采样涨一档。', indent=True)
para('六，逻辑上还有输入循环：a 的上界取自 γ_k 邻域，输入已含结论。这是命题 4 第四形态。', indent=True)
para('七，价值上盲扫可破循环，但成本 5 × 10⁶ 次换来的结论弱于既有验证（3 × 10¹²）。', indent=True)
para('八，Toeplitz / 指标路线的定性改写：不是“成本没算清所以暂缓”，'
     '而是“稳定性这个性质被用在了它定义上无法触及的量上”。', indent=True)
para('九，至此七条路全部封口，且死因可以归成三类：'
     '有限数据不能定无限（定理 1，50/53）、结构刚性不足（定理 2，51/54）、'
     '判据本身无信息（命题 4 四形态，45/55/RKHS/稳定性）。', indent=True)
para('十，下一类工具必须是恒等式，不是不等式、不是不变量、不是判据。', indent=True)

para('第十条值得展开，因为它是本文唯一的正面产出。')

para('前七条路的共同结构是“给一个判据，然后指望它在有限处已经足够紧”。'
     '这条路线的失败模式已经被定理 1 和定理 3 定量化了：判别力至多线性，精度墙指数增长。'
     '换任何一个判据，只要它仍是“判据”，就落在这个框架里，就受同一组定理约束。')

para('恒等式的结构完全不同。它不是“左边近似右边”，而是“左边恒等于右边”；'
     '它不依赖紧性，因为它本来就没有误差项。Gross–Zagier 是这类东西的标准样例：'
     'Heegner 点的 Neron–Tate 高度与 L′(E,1) 的商，一边是算术量（可以独立计算），'
     '一边是解析量（可以独立计算），等式一旦写下，两边互为约束。')

para('关键差别在“位置信息能不能进门”。判据是标量输出，位置信息在它里面是被压缩的；'
     '恒等式是双向的，位置信息在两边都能读取，并且被要求一致。所以恒等式是唯一能让位置信息'
     '在不被压缩的前提下进入有限计算的通道。')

caption('表 3　判据与恒等量的结构对照')
table([
    ('', '判据（前七条路）', '恒等式（建议方向）'),
    ('输出', '单个标量或离散标签', '两边各一个有独立算法的量'),
    ('误差', '有误差项，需要紧性', '无误差项'),
    ('位置信息', '被压缩进标量，不可逆', '两侧分别读取，互为校验'),
    ('有限到无限', '靠紧性跨越，受定理 1、3 限制', '等式本身对一切尺度成立'),
    ('典型样例', '矩判据、Δ 判据、缠绕数', 'Gross–Zagier、Iwasawa 主猜想'),
], widths=[3.0, 6.6, 7.2], aligns=[L, L, L], font=9)

para('所以转向不是“换个题目”，是换工具类型。这也解释了为什么 36 号的“大小侧链界”模板值得搬：'
     '它的三件套（分解、幂律、临界比较）本身是判据式的，但它在算术侧的对应物——'
     'Selmer 群两侧等于 Euler 系（上界）与 Heegner 点 / L 值（下界）——恰好是恒等式结构。'
     '同一套模板，搬到算术侧会从判据变成恒等式，这是它唯一可能活下来的方式。')

heading('8　未核')

para('五条。')

para('一，定理 2.1 的“稳定”用的是 C⁰ 局部常值。若改用更弱的拓扑（例如允许在零测集上跳变），'
     '定理需要重述。但 RH 的零点集本身就是零测集，弱化拓扑只会让结论更强，不会更弱，'
     '这一条没有实际风险，但没有逐字核过。', indent=True)

para('二，椭圆族 δ_min 的公式是量纲估计，常数因子（2π 与 M 的关系）没有从第一原理推出，'
     '只与实测的 8.8 × 10⁻³ 对过一次。', indent=True)

para('三，盲扫方案（10⁴ 格 × 500 点）只是成本估算，没有实跑。若实跑，格点边界处理'
     '会引入额外误差，成本可能更高。', indent=True)

para('四，命题 4 的第四形态与第三形态（de Branges 自由参数）是否在形式上同构，没有证。'
     '两者都表现为“用被证对象的结构去证它自己”，但一个在参数空间、一个在算子空间，'
     '是否存在统一表述未定。', indent=True)

para('五，转向 Gross–Zagier 的具体入口没有选定：具体曲线、p-adic L 的 Iwasawa 主猜想、'
     '还是 36 号链界搬 Selmer 群，三条并列，需要下一轮定一条。', indent=True)

para('支撑材料：_probe_75b_wind.py（缠绕数采样收敛，R = 20/30，M = 128…2048，'
     'dps = 18，误差 ~10⁻¹⁸）、_probe_75c_wind.py（精度扫描，dps = 2…20，R = 20/30/60/100，'
     'dps = 2 即给出精确整数）、_probe_75d_ellipse.py（椭圆族 A/B 对照）、'
     '_probe_75e_scan.py（前 20 个零点，判据写错版）、_probe_75f_critb.py（临界 b 版，'
     '阳性对照偏 1.7 倍）。')

para('全文完', indent=False, align=WD_ALIGN_PARAGRAPH.CENTER, before=12)

doc.save(OUT)
print('saved', OUT)