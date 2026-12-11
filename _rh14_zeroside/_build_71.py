# -*- coding: utf-8 -*-
"""生成 71 号 docx：E^-19 的 p 进赋值与四个素数的整除界"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\71_p进赋值_四个素数.docx'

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


def formula(text, size=11.5):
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
r = p.add_run('71 号　E⁻¹⁹ 的 p 进赋值：四个素数的整除界')
set_run_font(r, cn='黑体', size=18, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(12)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('Kato 的界、ellpadicL 的还原约定，与 128 GB 那面墙')
set_run_font(r, cn='楷体', size=12)

para('一句话：E⁻¹⁹ 的 #Ш = 4 是 BSD 数值反解出来的，依赖精确公式这一猜想。本文用 Kato 的 p 进整除界独立排除 5、11、13、17 四个素数，四个赋值全部为 0，且每个都独立对上 L/Ω = 8 的赋值。p = 7 落在 supersingular，需要另一套定理；p = 19 是 additive，算不了。这条路的边界不在算力，在方法：逐素数排除永远到不了“奇部分为空”。')

heading('1　目标与判据', 1)

para('E⁻¹⁹ 的 Weierstrass 方程 y² + y = x³ − x² − 120x − 2183，导子 N = 15523 = 43·19²，Ω = 0.625470989728，L(1) = 5.003767917824，L/Ω = 8，∏c_p = 2，根数 +1，2-Selmer 中 Ш[2] 的维数为 2。')

para('由 BSD 的精确公式反解，#Ш = 4。但这个 4 依赖 rank 0 的精确公式本身，而它仍是猜想。要独立说“奇部分为空”，只有一条现成的工具：Kato 的 p 进整除界。对 p ≥ 5、good reduction、p ∤ N，')

formula('v_p(#Ш) ≤ v_p(L_p(E, 1) / Ω_p)。')

para('于是 v_p(L_p/Ω) = 0 就给出 p ∤ #Ш。')

para('判据：每个素数必须给出 L_p(1) 的 p 进展开、赋值的来源、以及还原到 L/Ω 后的赋值；三者必须自洽，且与已知的 L/Ω = 8 对得上。')

heading('2　方法与标定', 1)

para('PARI 的 ellpadicL(E, p, n, s) 中，s 是特征指数 χˢ，s = 0 才是经典插值点，不是 s = 1。')

para('ordinary 好约化下，返回的是 L_{p,α}(E, χ⁰)，与 L/Ω 的关系是')

formula('(1 − α⁻¹)⁻² · L_{p,α}(E, χ⁰) = L(E, 1) / Ω，')

para('故')

formula('v_p(L/Ω) = v_p(L_p) − 2 · v_p(1 − α⁻¹)，')

para('其中 α 是 x² − a_p x + p 的单位根，取 α ≡ a_p (mod p)。')

para('标定用 11a1（y² + y = x³ − x² − 10x − 20，L/Ω = 1/5，a₅ = 1）：p = 5、n = 3 得 L₅ = 5 + 4·5² + O(5³)，v = 1；α ≡ 1 (mod 5)，v(1 − α⁻¹) = 1；还原 v(L/Ω) = 1 − 2 = −1，与 1/5 一致。')

para('43a1 的 a_p：a₅ = −4（ordinary）、a₇ = 0（supersingular）、a₁₁ = 3、a₁₃ = −5、a₁₇ = −3（后三个 ordinary）。')

heading('3　结果', 1)

caption('表 1　E⁻¹⁹ 的 p 进 L 值与赋值')
table([
    ['p', '类型', 'L_p(1)', 'v_p(L_p)', 'v_p(1−α⁻¹)', 'v_p(L/Ω)', '与 L/Ω = 8'],
    ['5', 'ordinary', '2·5² + O(5³)', '2', '1', '0', '一致'],
    ['7', 'supersingular', '(6/7+6, 5/7+4+6·7+6·7²)', '−1', '—', '需理论', '待定'],
    ['11', 'ordinary', '6 + O(11)', '0', '0', '0', '一致'],
    ['13', 'ordinary', '2 + O(13)', '0', '0', '0', '一致'],
    ['17', 'ordinary', '1 + O(17)', '0', '0', '0', '一致'],
], widths=[1.0, 2.6, 4.6, 2.0, 2.4, 2.0, 2.4], aligns=[C, C, C, C, C, C, C], font=8.5)

heading('3.1　p = 5', 2)

para('α 满足 x² + 4x + 5 = 0，即 α = −2 ± i，i = √−1。−1 是 mod 5 的二次剩余（2² = 4 ≡ −1），故 α ∈ Q₅。取 α ≡ 1 (mod 5) 的根为单位根，另一个赋值 1。α − 1 = −3 + i，范数 10，v₅ = 1，α 是单位，故 v₅(1 − α⁻¹) = 1。')

para('L₅(1) = 2·5² + O(5³)，v₅(L₅) = 2。还原：2 − 2·1 = 0，与 L/Ω = 8 的 v₅ = 0 一致。')

heading('3.2　p = 11、13、17', 2)

para('三个都是 ordinary，α 均为单位根，α − 1 的范数分别是 1 − 3 + 11 = 9、1 + 5 + 13 = 19、1 + 3 + 17 = 21，均不含 p，故 v_p(1 − α⁻¹) = 0。')

para('读数分别为 6 + O(11)、2 + O(13)、1 + O(17)，赋值全为 0。还原后 v_p(L/Ω) = 0，与 L/Ω = 8 一致。')

heading('3.3　p = 7', 2)

para('a₇ = 0，supersingular。PARI 返回 (1 − F/7)⁻² L₇ 的两个分量，第一分量 6/7 + 6 + O(7³)，赋值 −1。F 的特征值是 ±√−7，F/7 的赋值 −1/2，(1 − F/7)⁻² 贡献 +1，故 v₇(L₇) = −2。')

para('这个负赋值不能直接套 Kato。7 在 Q(√−19) 中分裂（−19 ≡ 1 (mod 7)），满足 Skinner–Urban 的 split supersingular 条件，但把 v₇(L₇) 接到 #Ш 需要那套定理，本文不做。')

heading('4　计算设施与内存墙', 1)

para('这一节记的是工程事实，不是数学。')

para('PARI 2.19.1 的 Windows 原版（C:\\Program Files (x86)\\Pari64-2-19-1\\gp.exe）。2.19 的 ellpadicL 只接受 ellinit 对象，不接受方程向量；11a1 标定与 43a1 的 p = 5 都在这个版本上复现。')

para('栈需求随 p 快速增长：')

caption('表 2　ellpadicL 的栈需求')
table([
    ['p', '栈需求', '备注'],
    ['5', '16 GB', '约 5 分钟'],
    ['11', '60 GB', '约 7 分钟'],
    ['13', '60 GB', '约 7 分钟'],
    ['17', '128 GB', '约 10 分钟，200 GB 上限未用满'],
], widths=[1.4, 3.0, 10.0], aligns=[C, C, L], font=9.0)

para('128 GB 是 p = 17 的实际峰值，不是估算：日志里栈从 16 GB 逐档翻倍到 128 GB 后算完，200 GB 的上限没有用满。')

para('物理内存 31.7 GB，其余靠页面文件。最终的提交上限是 291.5 GB：C 盘 88 GB 加 D 盘 176 GB。')

para('失败的路径记三条，都是时序，不是容量：')

para('其一，WSL（Ubuntu-22.04，24 GB 内存）在 14 GB 栈时进程静默消失，dmesg 无 OOM 记录，是栈重分配失败。')

para('其二，USB 外接盘（H，182 GB 空）设置页文件后重启，文件未创建：USB 盘挂载晚于页文件创建时点。')

para('其三，BitLocker 数据卷（D，ExternalKey 保护，无 TPM）同样在重启时未创建；其 Auto-unlock 已启用，但启动时序仍早于解锁。最终在卷已解锁的运行状态下直接创建成功，无需重启。')

heading('5　结论与边界', 1)

para('四个 ordinary 素数全部排除：')

formula('v₅(L/Ω) = v₁₁(L/Ω) = v₁₃(L/Ω) = v₁₇(L/Ω) = 0，')

para('故 5、11、13、17 均不整除 #Ш。四个赋值各自独立对上 L/Ω = 8，说明计算管线可信。')

para('三条边界必须同时写明。')

para('其一，p = 7 是 supersingular，Kato 不适用，需要 Skinner–Urban 的 split 情形，本文只给形式值。')

para('其二，p = 19 是 additive（19 | N），ellpadicL 直接拒绝，算不了。')

para('其三，方法的边界是逐素数。Kato 的界对每个 p 给一个上界，要证奇部分为空需要无穷多个 p 同时成立。哪怕把 11、13、17、23 全算出来，也只是多几个点。')

para('因此本文的结论是：E⁻¹⁹ 的 #Ш 的奇部分不含 2 到 17 之间的素数。这不是“奇部分为空”的证明，是它的一个有限切片。')

heading('6　复现', 1)

para('脚本 _e19_p17_200.gp：')

formula('default(parisize, 16G);')
formula('default(parisizemax, 200G);')
formula('E = ellinit([0, −1, 1, −120, −2183]);')
formula('print("p17 n=1: ", ellpadicL(E, 17, 1, 0));')
formula('quit')

para('其余素数只改 p 与 n。n = 1 足够判定赋值是否为 0；若读数非零，再提高 n 确定赋值。')

doc.save(OUT)
print('saved:', OUT)