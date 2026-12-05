# -*- coding: utf-8 -*-
import win32com.client as win32
from pathlib import Path

BASE = Path(r"C:\proj2\_rh14_zeroside")
SRC = BASE / "RH_ZeroSide_v1_EN.docx"
PDF = BASE / "RH_ZeroSide_v1_EN.pdf"

word = win32.Dispatch("Word.Application")
word.Visible = False
word.DisplayAlerts = 0
doc = word.Documents.Open(str(SRC))

# ---------- page setup: A4, 2.5cm margins ----------
ps = doc.PageSetup
CM = 28.3465
ps.PageWidth = 21.0 * CM
ps.PageHeight = 29.7 * CM
ps.TopMargin = 2.5 * CM
ps.BottomMargin = 2.5 * CM
ps.LeftMargin = 2.5 * CM
ps.RightMargin = 2.5 * CM


def sty(idx):
    try:
        return doc.Styles(idx)
    except Exception as e:
        print("style", idx, "fail:", e)
        return None


def base_font(s, size, bold=False, italic=False):
    s.Font.Name = "Times New Roman"
    s.Font.NameFarEast = "宋体"
    s.Font.Size = size
    s.Font.Bold = bold
    s.Font.Italic = italic
    s.Font.Color = 0


def zero_indent(pf):
    try:
        pf.CharacterUnitFirstLineIndent = 0
    except Exception:
        pass
    pf.FirstLineIndent = 0
    pf.LeftIndent = 0
    pf.RightIndent = 0


# ---------- Normal ----------
s = sty(-1)
if s:
    base_font(s, 10.5)
    pf = s.ParagraphFormat
    pf.Alignment = 3          # justify
    pf.LineSpacingRule = 1    # 1.5 lines
    pf.SpaceBefore = 0
    pf.SpaceAfter = 0
    zero_indent(pf)
    try:
        pf.CharacterUnitFirstLineIndent = 2
    except Exception:
        pf.FirstLineIndent = 14

# ---------- headings ----------
for idx, size, before, after in ((-2, 12, 12, 6), (-3, 10.5, 8, 4), (-4, 10.5, 6, 3)):
    s = sty(idx)
    if s:
        base_font(s, size, bold=True)
        pf = s.ParagraphFormat
        pf.Alignment = 0
        pf.SpaceBefore = before
        pf.SpaceAfter = after
        pf.KeepWithNext = True
        pf.LineSpacingRule = 1
        zero_indent(pf)

# ---------- block quote & code ----------
for name in ("BlockQuote", "Block Text", "Quoted Text"):
    try:
        s = doc.Styles(name)
        base_font(s, 10)
        pf = s.ParagraphFormat
        pf.LineSpacingRule = 0
        pf.SpaceBefore = 6
        pf.SpaceAfter = 6
        pf.LeftIndent = 20
        pf.RightIndent = 20
        zero_indent(pf)
        pf.LeftIndent = 20
        pf.RightIndent = 20
        break
    except Exception:
        continue

for name in ("Source Code", "SourceCode"):
    try:
        s = doc.Styles(name)
        s.Font.Name = "Consolas"
        s.Font.NameFarEast = "宋体"
        s.Font.Size = 9
        s.Font.Color = 0
        pf = s.ParagraphFormat
        pf.LineSpacingRule = 0
        pf.SpaceBefore = 3
        pf.SpaceAfter = 3
        zero_indent(pf)
        break
    except Exception:
        continue

# ---------- title / subtitle ----------
title_txt = "The Zero-Free Half-Plane for the Riemann Hypothesis"
sub_txt = "From a Chebyshev-type bound"
ver_txt = "November 2026"

for i in range(1, min(6, doc.Paragraphs.Count) + 1):
    p = doc.Paragraphs(i)
    txt = p.Range.Text.strip()
    if txt.startswith(title_txt):
        try:
            p.Style = -63  # wdStyleTitle
        except Exception:
            pass
        p.Range.Font.Name = "Times New Roman"
        p.Range.Font.NameFarEast = "宋体"
        p.Range.Font.Size = 15
        p.Range.Font.Bold = True
        p.Range.Font.Italic = False
        p.Range.Font.Color = 0
        p.Format.Alignment = 1
        p.Format.SpaceBefore = 0
        p.Format.SpaceAfter = 6
        p.Format.FirstLineIndent = 0
    elif txt.startswith(sub_txt):
        p.Range.Font.Name = "Times New Roman"
        p.Range.Font.NameFarEast = "宋体"
        p.Range.Font.Size = 12
        p.Range.Font.Bold = False
        p.Range.Font.Color = 0
        p.Format.Alignment = 1
        p.Format.SpaceAfter = 6
        p.Format.FirstLineIndent = 0
    elif txt.startswith(ver_txt):
        p.Range.Font.Name = "Times New Roman"
        p.Range.Font.NameFarEast = "宋体"
        p.Range.Font.Size = 10.5
        p.Range.Font.Bold = False
        p.Range.Font.Color = 0
        p.Format.Alignment = 1
        p.Format.SpaceAfter = 16
        p.Format.FirstLineIndent = 0

# ---------- captions (table titles) ----------
try:
    s = doc.Styles(-5)  # wdStyleCaption
    base_font(s, 9, bold=True)
    pf = s.ParagraphFormat
    pf.Alignment = 1
    pf.SpaceBefore = 6
    pf.SpaceAfter = 3
    pf.KeepWithNext = True
    zero_indent(pf)
except Exception as e:
    print("caption fail:", e)

# ---------- tables ----------
WIDTHS = {
    5: ([13, 14, 38, 7, 28], [20, 32, 24, 10, 14], [6, 16, 31, 23, 24], [26, 33, 10, 12, 19]),
    3: ([22, 50, 28], [8, 46, 46], [20, 40, 40]),
    4: ([22, 30, 26, 22],),
}

print("tables:", doc.Tables.Count)
for ti in range(1, doc.Tables.Count + 1):
    t = doc.Tables(ti)
    ncol = t.Columns.Count
    try:
        t.PreferredWidthType = 2
        t.PreferredWidth = 100
    except Exception:
        pass
    # header repeat + no row split
    try:
        t.Rows(1).HeadingFormat = True
    except Exception:
        pass
    for ri in range(1, t.Rows.Count + 1):
        try:
            t.Rows(ri).AllowBreakAcrossPages = False
        except Exception:
            pass
    # column widths
    try:
        cand = WIDTHS.get(ncol, [])
        pick = None
        if ncol == 5:
            # distinguish by header text
            hdr = t.Cell(1, 1).Range.Text.strip().lower()
            if hdr in ("id",):
                pick = cand[2]
            elif hdr in ("statement",):
                pick = cand[3]
            elif hdr in ("date",):
                pick = cand[0]
        elif ncol == 3:
            hdr = t.Cell(1, 1).Range.Text.strip().lower()
            if hdr in ("stage",):
                pick = cand[0]
            elif hdr in ("step",):
                pick = cand[1]
            elif hdr == "":
                pick = cand[2]
        if pick and len(pick) == ncol:
            for ci, w in enumerate(pick, start=1):
                t.Columns(ci).PreferredWidthType = 2
                t.Columns(ci).PreferredWidth = w
    except Exception as e:
        print("width fail t%d:" % ti, e)
    # fonts / paragraphs
    t.Range.Font.Name = "Times New Roman"
    t.Range.Font.NameFarEast = "宋体"
    t.Range.Font.Size = 9
    t.Range.Font.Color = 0
    t.Range.ParagraphFormat.LineSpacingRule = 0
    t.Range.ParagraphFormat.SpaceBefore = 1
    t.Range.ParagraphFormat.SpaceAfter = 1
    zero_indent(t.Range.ParagraphFormat)
    try:
        t.Range.ParagraphFormat.Alignment = 0  # left
    except Exception:
        pass
    # header row centered
    try:
        t.Rows(1).Range.ParagraphFormat.Alignment = 1
        t.Rows(1).Range.Font.Bold = True
    except Exception:
        pass
    # first column centered
    try:
        for c in t.Columns(1).Cells:
            c.Range.ParagraphFormat.Alignment = 1
    except Exception:
        pass

# ---------- footer page numbers ----------
for sec in doc.Sections:
    try:
        f = sec.Footers(1)
        f.PageNumbers.Add(1, False)  # 1 = center
        f.Range.ParagraphFormat.Alignment = 1
        f.Range.Font.Name = "Times New Roman"
        f.Range.Font.Size = 9
        f.Range.Font.Color = 0
        f.Range.ParagraphFormat.FirstLineIndent = 0
    except Exception as e:
        print("footer fail:", e)

doc.Save()
doc.ExportAsFixedFormat(str(PDF), 17)
print("pages:", doc.ComputeStatistics(2))  # wdStatisticPages
doc.Close(False)
word.Quit()
print("done")
