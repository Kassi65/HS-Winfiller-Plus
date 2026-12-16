"""Schriften, Farben und Bausteine für die PDF-Anleitung (alle Sprachen)."""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Flowable, KeepTogether, Paragraph, Spacer, Table, TableStyle

# ---- Schriften und Farben ------------------------------------------------------------------
F = Path("C:/Windows/Fonts")
pdfmetrics.registerFont(TTFont("Segoe", str(F / "segoeui.ttf")))
pdfmetrics.registerFont(TTFont("Segoe-Bold", str(F / "segoeuib.ttf")))
pdfmetrics.registerFont(TTFont("Segoe-Italic", str(F / "segoeuii.ttf")))
pdfmetrics.registerFont(TTFont("Segoe-Semi", str(F / "seguisb.ttf")))
pdfmetrics.registerFont(TTFont("Mono", str(F / "consola.ttf")))
pdfmetrics.registerFont(TTFont("Mono-Bold", str(F / "consolab.ttf")))
pdfmetrics.registerFontFamily("Segoe", normal="Segoe", bold="Segoe-Bold", italic="Segoe-Italic", boldItalic="Segoe-Bold")
pdfmetrics.registerFontFamily("Mono", normal="Mono", bold="Mono-Bold", italic="Mono", boldItalic="Mono-Bold")

BLUE = colors.HexColor("#1E3A8A")
TEAL = colors.HexColor("#0E7490")
CYAN = colors.HexColor("#22D3EE")
TEXT = colors.HexColor("#1F2937")
GREY = colors.HexColor("#6B7280")
LINE = colors.HexColor("#D1D5DB")
SOFT = colors.HexColor("#F1F5F9")
NOTE_BG = colors.HexColor("#ECFEFF")

body = ParagraphStyle("body", fontName="Segoe", fontSize=10, leading=14.5, textColor=TEXT, spaceAfter=6)
small = ParagraphStyle("small", parent=body, fontSize=8.5, leading=11.5, spaceAfter=0)
cell = ParagraphStyle("cell", parent=body, fontSize=9, leading=12, spaceAfter=0)
cellcode = ParagraphStyle("cellcode", parent=cell, fontName="Mono", fontSize=8.8)
h1 = ParagraphStyle("h1", fontName="Segoe-Semi", fontSize=18, leading=23, textColor=BLUE, spaceBefore=4, spaceAfter=10,
                    keepWithNext=1)
h2 = ParagraphStyle("h2", fontName="Segoe-Semi", fontSize=13, leading=17, textColor=TEAL, spaceBefore=10, spaceAfter=5,
                    keepWithNext=1)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=14, bulletIndent=3, spaceAfter=3)
step = ParagraphStyle("step", parent=body, leftIndent=18, bulletIndent=0, spaceAfter=4)
code = ParagraphStyle("code", fontName="Mono", fontSize=9, leading=12.5, textColor=TEXT)


def P(text, style=body):
    return Paragraph(text, style)


def bullets(items):
    return [Paragraph(t, bullet, bulletText="•") for t in items]


def steps(items):
    return [Paragraph(t, step, bulletText=f"{i}.") for i, t in enumerate(items, 1)]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def box(content, bg=NOTE_BG, border=CYAN, title=None):
    """Hinweiskasten."""
    parts = []
    if title:
        parts.append(Paragraph(f"<b>{title}</b>", ParagraphStyle("bt", parent=cell, spaceAfter=3)))
    parts += [Paragraph(c, cell) if isinstance(c, str) else c for c in content]
    t = Table([[parts]], colWidths=[170 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 3, border),
        ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return KeepTogether([Spacer(1, 3), t, Spacer(1, 8)])


def codeblock(lines):
    t = Table([[Paragraph(esc(l).replace(" ", "&nbsp;") or "&nbsp;", code)] for l in lines], colWidths=[170 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), SOFT),
        ("BOX", (0, 0), (-1, -1), 0.5, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 0.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0.6),
        ("TOPPADDING", (0, 0), (-1, 0), 6), ("BOTTOMPADDING", (0, -1), (-1, -1), 6),
    ]))
    return KeepTogether([t, Spacer(1, 8)])


def table(rows, widths, code_cols=(0,), header=True):
    data = []
    for r, row in enumerate(rows):
        out = []
        for c, v in enumerate(row):
            if r == 0 and header:
                out.append(Paragraph(f"<b>{v}</b>", ParagraphStyle("th", parent=cell, textColor=colors.white)))
            else:
                out.append(Paragraph(v, cellcode if c in code_cols else cell))
        data.append(out)
    # kurze Tabellen nicht auf zwei Seiten verteilen
    t = Table(data, colWidths=[w * mm for w in widths], repeatRows=1 if header else 0, splitByRow=len(rows) > 9)
    style = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 3.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
    ]
    if header:
        style.append(("BACKGROUND", (0, 0), (-1, 0), TEAL))
    for r in range(1 if header else 0, len(rows)):
        if r % 2 == 0:
            style.append(("BACKGROUND", (0, r), (-1, r), SOFT))
    t.setStyle(TableStyle(style))
    return t


class Screenshot(Flowable):
    """Screenshot mit nummerierten Markierungen (Koordinaten in Bildpunkten des Screenshots)."""

    def __init__(self, path, width, marks):
        super().__init__()
        self.hAlign = "CENTER"
        self.w = width
        self.img = ImageReader(str(path))
        iw, ih = self.img.getSize()
        self.scale = width / iw
        self.h = ih * self.scale
        self.marks = marks

    def wrap(self, aw, ah):
        return self.w, self.h

    def draw(self):
        c = self.canv
        c.drawImage(self.img, 0, 0, self.w, self.h)
        c.setStrokeColor(LINE)
        c.rect(0, 0, self.w, self.h, stroke=1, fill=0)
        for n, (x, y) in self.marks.items():
            px, py = x * self.scale, self.h - y * self.scale
            c.setFillColor(colors.HexColor("#DC2626"))
            c.setStrokeColor(colors.white)
            c.setLineWidth(1.2)
            c.circle(px, py, 7.5, stroke=1, fill=1)
            c.setFillColor(colors.white)
            c.setFont("Segoe-Bold", 8.5)
            c.drawCentredString(px, py - 3, str(n))
