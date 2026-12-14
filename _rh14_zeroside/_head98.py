# -*- coding: utf-8 -*-
"""98 号构建：R[2] 与 R[3] 是什么"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r'C:\proj2\_rh14_zeroside\98_R2与R3.docx'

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
    pf.keep_with_next = True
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
        p.paragraph_format.keep_with_next = True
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
    if len(rows) <= 8:
        for rr in t.rows[:-1]:
            for cc in rr.cells:
                for pp in cc.paragraphs:
                    pp.paragraph_format.keep_with_next = True
    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0); sp.paragraph_format.space_after = Pt(0)
    sp.paragraph_format.line_spacing = 1.0
    r = sp.add_run(''); set_run_font(r, '宋体', 6)
    return t









