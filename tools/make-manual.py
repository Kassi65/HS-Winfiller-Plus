"""Erzeugt die Programm-Anleitung docs/HS-Winfiller+_Anleitung.pdf.

Aufruf (aus dem Repository-Wurzelverzeichnis):
    python tools/make-manual.py 4.0.328.500
"""
import sys
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (Flowable, Image, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle)

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
IMG = DOCS / "img"
VERSION = sys.argv[1] if len(sys.argv) > 1 else "4.0"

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
WARN_BG = colors.HexColor("#FEF3C7")

body = ParagraphStyle("body", fontName="Segoe", fontSize=10, leading=14.5, textColor=TEXT, spaceAfter=6)
small = ParagraphStyle("small", parent=body, fontSize=8.5, leading=11.5, spaceAfter=0)
cell = ParagraphStyle("cell", parent=body, fontSize=9, leading=12, spaceAfter=0)
cellcode = ParagraphStyle("cellcode", parent=cell, fontName="Mono", fontSize=8.8)
h1 = ParagraphStyle("h1", fontName="Segoe-Semi", fontSize=18, leading=23, textColor=BLUE, spaceBefore=4, spaceAfter=10)
h2 = ParagraphStyle("h2", fontName="Segoe-Semi", fontSize=13, leading=17, textColor=TEAL, spaceBefore=10, spaceAfter=5)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=14, bulletIndent=3, spaceAfter=3)
step = ParagraphStyle("step", parent=body, leftIndent=18, bulletIndent=0, spaceAfter=4)
code = ParagraphStyle("code", fontName="Mono", fontSize=9, leading=12.5, textColor=TEXT)


def P(text, style=body):
    return Paragraph(text, style)


def bullets(items):
    return [Paragraph(t, bullet, bulletText="•") for t in items]


def steps(items):
    return [Paragraph(t, step, bulletText=f"{i}.") for i, t in enumerate(items, 1)]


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
    t = Table([[Paragraph(l.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace(" ", "&nbsp;") or "&nbsp;", code)]
               for l in lines], colWidths=[170 * mm])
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
    t = Table(data, colWidths=[w * mm for w in widths], repeatRows=1 if header else 0)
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


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Screenshot(Flowable):
    """Screenshot mit nummerierten Markierungen."""

    def __init__(self, path, width, marks):
        super().__init__()
        self.path, self.w = str(path), width
        from reportlab.lib.utils import ImageReader
        self.img = ImageReader(self.path)
        iw, ih = self.img.getSize()
        self.scale = width / iw
        self.h = ih * self.scale
        self.ih = ih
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


def on_page(canv, doc):
    canv.saveState()
    w, h = A4
    if doc.page > 1:
        canv.setFont("Segoe", 8)
        canv.setFillColor(GREY)
        canv.drawString(20 * mm, h - 12 * mm, f"HS-Winfiller+ {VERSION.rsplit('.', 2)[0]} – Programm-Anleitung")
        canv.drawRightString(w - 20 * mm, h - 12 * mm, "HubeSoft")
        canv.setStrokeColor(LINE)
        canv.line(20 * mm, h - 13.5 * mm, w - 20 * mm, h - 13.5 * mm)
        canv.drawCentredString(w / 2, 10 * mm, f"Seite {doc.page}")
    canv.restoreState()


# ---- Inhalt ---------------------------------------------------------------------------------
story = []

# Titelseite
story += [Spacer(1, 45 * mm), Image(str(IMG / "icon.png"), 62 * mm, 62 * mm), Spacer(1, 12 * mm)]
story.append(P("HS-Winfiller+", ParagraphStyle("t", fontName="Segoe-Semi", fontSize=34, leading=40, alignment=TA_CENTER, textColor=BLUE)))
story.append(P("Tastatur-Makro-Abspieler", ParagraphStyle("st", fontName="Segoe", fontSize=15, leading=20, alignment=TA_CENTER, textColor=TEAL)))
story.append(Spacer(1, 6 * mm))
story.append(P("Programm-Anleitung", ParagraphStyle("st2", fontName="Segoe-Semi", fontSize=13, leading=18, alignment=TA_CENTER, textColor=TEXT)))
story.append(Spacer(1, 50 * mm))
story.append(P(f"Version {VERSION}<br/>© HubeSoft 2000–2026", ParagraphStyle("v", parent=body, alignment=TA_CENTER, textColor=GREY)))
story.append(PageBreak())

# Inhalt
story.append(P("Inhalt", h1))
toc = ["Was ist HS-Winfiller+?", "Start und Einstellungen", "Die Oberfläche", "Schnellstart: ein Script ausführen",
       "Die Datentabelle", "Das Befehlsscript", "Befehlsübersicht", "Tasten-Codes", "Mausbefehle",
       "Parameter (Wartezeiten)", "Abbrechen, Tastenkürzel, Protokoll", "Beispiele",
       "Hinweise und Fehlerbehebung", "Unterschiede zur Version 1.x"]
story += [Paragraph(t, step, bulletText=f"{i}.") for i, t in enumerate(toc, 1)]
story.append(PageBreak())

# 1
story.append(P("1  Was ist HS-Winfiller+?", h1))
story.append(P("HS-Winfiller+ überträgt Daten aus einer Tabelle automatisch in die Eingabemasken anderer "
               "Windows-Programme, zum Beispiel einer Artikel- oder Kundenverwaltung. Dazu tippt es die Werte so ein, als säße jemand an der "
               "Tastatur: Feldinhalt, Tabulator, nächster Feldinhalt, Enter …"))
story.append(P("Zwei Dateien steuern den Ablauf:"))
story += bullets([
    "<b>Datentabelle</b> – eine Tab-getrennte Textdatei (<font name='Mono'>.txt</font> oder "
    "<font name='Mono'>.dat</font>), z.B. als „Text (Tabstopp-getrennt)“ aus Excel gespeichert, oder eine "
    "direkt importierte Excel-Datei. Jede Zeile ist ein Datensatz.",
    "<b>Befehlsscript</b> (<font name='Mono'>.fil</font>) – legt Zeile für Zeile fest, was eingegeben wird: "
    "welche Spalte, welche Tasten, auf welches Fenster gewartet wird usw.",
])
story.append(P("Das Script wird für <b>jede Tabellenzeile einmal</b> von oben nach unten abgearbeitet – entweder für "
               "eine einzelne Zeile („Zeilenweise“) oder automatisch für alle folgenden Zeilen („als Schleife“)."))
story.append(box(["HS-Winfiller+ ist der Nachfolger des VB6-Programms <b>HS_WinFiller 1.x</b>. Vorhandene "
                  "<font name='Mono'>.fil</font>-Scripts und Datendateien können unverändert weiterverwendet werden."]))

# 2
story.append(P("2  Start und Einstellungen", h1))
story += bullets([
    "Das Programm besteht aus einer einzigen Datei <font name='Mono'>HS-Winfiller+.exe</font>. Eine Installation "
    "ist nicht nötig; die Datei kann in einen beliebigen Ordner kopiert und per Doppelklick gestartet werden.",
    "Voraussetzung: Windows 10 oder 11 (64 Bit). Weitere Software (.NET, VB-Runtime, OCX) wird nicht benötigt.",
    "Beim Start werden das zuletzt benutzte Script und die zuletzt benutzte Datentabelle automatisch geladen.",
    "Optional kann ein Script beim Aufruf übergeben werden: "
    "<font name='Mono'>HS-Winfiller+.exe \"C:\\Scripts\\Beispiel.fil\"</font>.",
    "Alle Einstellungen (Wartezeiten, zuletzt benutzte Dateien, Darstellung, „immer im Vordergrund“) werden "
    "beim Beenden in der Registry unter <font name='Mono'>HKEY_CURRENT_USER\\Software\\HS-Winfiller+</font> "
    "gespeichert.",
    "Beim allerersten Start übernimmt HS-Winfiller+ die zuletzt benutzten Dateien aus dem alten Programm "
    "HS_WinFiller 1.x, falls vorhanden.",
])

# 3
story.append(PageBreak())
story.append(P("3  Die Oberfläche", h1))
story.append(Screenshot(IMG / "hauptfenster.png", 170 * mm, {
    1: (390, 50), 2: (842, 98), 3: (10, 172), 4: (480, 300), 5: (160, 410),
    6: (815, 400), 7: (110, 622), 8: (780, 622), 9: (6, 818), 10: (711, 805),
}))
story.append(Spacer(1, 8))
story.append(table([
    ["Nr.", "Bereich", "Funktion"],
    ["1", "Befehlsleiste", "Script öffnen/speichern, Datentabelle öffnen/speichern, Excel-Import. Rechts: "
                           "Darstellung (System, Hell, Dunkel) und Hilfe mit der vollständigen Befehlsliste."],
    ["2", "Maus-Position", "Schaltfläche <b>M</b> (Alt+M) merkt die aktuelle Mausposition für Mausbefehle; "
                           "„aktuell“ zeigt die Position laufend an (siehe Kapitel 9)."],
    ["3", "Datentabelle", "Die geladenen Daten. Spaltenköpfe sind die Spaltennummern (ab 0), links die "
                          "Zeilennummern (ab 1). Die markierte Zeile ist die aktuelle Zeile."],
    ["4", "Tasten-Codes", "Ein Klick fügt den Code an der Cursorposition im Script ein, z.B. "
                          "<font name='Mono'>{TAB}</font>. Orange: Umschalttasten Shift, Strg, Alt."],
    ["5", "Präfix-Hinweise", "Kurzübersicht der wichtigsten Befehle."],
    ["6", "Parameter", "Wartezeit bei Start, Wartezeit bei k, Wartezeit bei F, Versuche bei F, Fehler melden "
                       "(siehe Kapitel 10)."],
    ["7", "Befehlsscript", "Editor mit Zeilennummern; Befehle sind farbig hervorgehoben. Während der "
                           "Ausführung ist die aktuelle Scriptzeile gelb hinterlegt."],
    ["8", "Protokoll", "Jeder ausgeführte Befehl mit Uhrzeit, dazu Meldungen. Kann gelöscht und gespeichert werden."],
    ["9", "Ausführen", "<b>Zeilenweise</b> (Alt+Z), <b>als Schleife</b> (Alt+L), <b>STOP</b> (Alt+S), "
                       "<b>Aufzeichnen</b> (Kapitel 6), „immer im Vordergrund“."],
    ["10", "Status", "Aktuelle Zeile/Spalte und Anzahl der Tabellenzeilen; „Gehe zu Zeile“ setzt die aktuelle "
                     "Zeile. Ganz rechts: Beenden (Alt+B)."],
], [12, 32, 126], code_cols=()))

# 4
story.append(PageBreak())
story.append(P("4  Schnellstart: ein Script ausführen", h1))
story += steps([
    "<b>Datentabelle laden:</b> „Tabelle öffnen“ (Tab-getrennte Textdatei) oder „Excel-Import“. "
    "Enthält das Script eine Zeile <font name='Mono'>'INCLUDE &lt;Datei&gt;</font>, wird die Tabelle "
    "automatisch mitgeladen.",
    "<b>Script laden oder schreiben:</b> „Script öffnen“ oder direkt im Editor tippen. Mit „Speichern“ "
    "(Strg+S) sichern.",
    "<b>Startzeile wählen:</b> In der Tabelle auf die gewünschte Zeile klicken oder unten „Gehe zu Zeile“ "
    "verwenden.",
    "<b>Zielprogramm vorbereiten:</b> Die Eingabemaske im Zielprogramm öffnen.",
    "<b>Starten:</b> „Zeilenweise“ für genau eine Tabellenzeile oder „als Schleife“ für alle Zeilen ab "
    "der aktuellen.",
    "Steht im Script kein Fensterbefehl (<font name='Mono'>W</font>, <font name='Mono'>F</font>, "
    "<font name='Mono'>f</font>), gehen die Tasten an das Fenster, das gerade im Vordergrund ist. Dann eine "
    "<b>Wartezeit bei Start</b> einstellen (z.B. 5 s) und in dieser Zeit ins Zielprogramm klicken.",
    "<b>Beobachten und ggf. abbrechen:</b> Die aktuelle Scriptzeile ist gelb markiert; mit der Taste "
    "<b>Pause</b> oder <b>Strg+Alt+X</b> wird sofort gestoppt – auch wenn das Zielprogramm im "
    "Vordergrund ist.",
])
story.append(box(["Nach jedem Scriptdurchlauf springt die aktuelle Zeile automatisch eine Tabellenzeile weiter. "
                  "„Zeilenweise“ kann also wiederholt geklickt werden, um Zeile für Zeile vorzugehen."],
                 title="Tipp"))
story.append(box(["Ist <b>keine</b> Datentabelle geladen, läuft das Script trotzdem einmal durch "
                  "(Spaltenbefehle liefern dann leere Werte). So lassen sich auch reine Tastenfolgen abspielen."]))

# 5
story.append(P("5  Die Datentabelle", h1))
story += bullets([
    "<b>Format:</b> Textdatei, Spalten durch Tabulator getrennt, Zeichensatz Windows (ANSI). Die Anzahl der "
    "Spalten ergibt sich aus der ersten nicht leeren Zeile. Leere Zeilen werden beim Laden übersprungen.",
    "<b>Excel-Import:</b> Liest das erste Tabellenblatt einer <font name='Mono'>.xlsx</font>- oder "
    "<font name='Mono'>.xls</font>-Datei. Anschließend wird angeboten, die Tabelle als Textdatei neben der "
    "Excel-Datei zu speichern. Excel selbst muss nicht installiert sein.",
    "<b>Spalten</b> werden ab <b>0</b> gezählt (erste Spalte = 0), <b>Zeilen</b> ab <b>1</b>.",
    "<b>Bearbeiten:</b> Doppelklick (oder F2) auf eine Zelle, Wert ändern, Enter. Geänderte Tabellen sind "
    "mit * markiert; beim Beenden wird gefragt, ob gespeichert werden soll.",
    "<b>Aktuelle Zeile:</b> Klick auf eine Zeile oder „Gehe zu Zeile“. Ein Klick auf eine Zelle setzt "
    "auch die aktuelle Spalte.",
])

# 6
story.append(P("6  Das Befehlsscript", h1))
story.append(P("Jede Zeile des Scripts ist ein Befehl. Das <b>erste Zeichen</b> bestimmt den Befehl, der Rest "
               "der Zeile ist der Wert dazu. <b>Groß- und Kleinschreibung wird unterschieden</b> – "
               "<font name='Mono'>K</font> und <font name='Mono'>k</font> sind verschiedene Befehle."))
story.append(codeblock(["'Kommentar: diese Zeile wird nicht ausgeführt",
                        "fArtikel           warte auf ein Fenster, dessen Titel 'Artikel' enthält",
                        "S0                 Inhalt von Spalte 0 eintippen",
                        "K{TAB}             Tabulator drücken",
                        "S1                 Inhalt von Spalte 1 eintippen",
                        "K{ENTER}           Enter drücken"]))
story.append(P("(Die Erläuterungen rechts dienen nur der Erklärung und gehören nicht ins Script.)", small))
story.append(Spacer(1, 6))
story += bullets([
    "Leere Zeilen und unbekannte Befehle werden übersprungen.",
    "Mit <font name='Mono'>'INCLUDE C:\\Pfad\\daten.txt</font> wird festgelegt, welche Datentabelle zum Script "
    "gehört; sie wird beim Öffnen des Scripts mitgeladen. Ein relativer Pfad (z.B. "
    "<font name='Mono'>'INCLUDE daten.txt</font> oder <font name='Mono'>'INCLUDE ..\\Daten\\daten.txt</font>) "
    "gilt ab dem Ordner, in dem das Script liegt.",
    "Bei Spaltennummern, Variablennummern usw. gilt: wo „2 Stellen“ angegeben ist, immer zweistellig "
    "schreiben, z.B. <font name='Mono'>A03</font> für Spalte 3.",
])

story.append(P("Script per Aufzeichnung erstellen", h2))
story.append(P("Statt die Tasten von Hand einzutragen, können Tastatureingaben im Zielprogramm aufgezeichnet "
               "werden. Sie erscheinen live als <font name='Mono'>k</font>-Zeilen im Befehlsscript."))
story += steps([
    "Den Cursor im Script in die Zeile setzen, <b>hinter</b> der die Aufzeichnung eingefügt werden soll "
    "(steht er in einer leeren Zeile, wird dort begonnen).",
    "<b>Aufzeichnen</b> klicken. Während der „Wartezeit bei Start“ ins Zielprogramm wechseln. Unter den "
    "Befehlserklärungen erscheint rot blinkend „Aufzeichnung läuft“.",
    "Im Zielprogramm wie gewohnt tippen. Jede Sondertaste (Tab, Enter, Pfeile, Pos1, Ende, Rück, Entf, Esc, "
    "F-Tasten …) und jede Strg-/Alt-Kombination schließt die Scriptzeile ab.",
    "<b>Ende:</b> dreimal hintereinander <b>Strg</b> drücken (oder STOP). Die Strg-Drücke werden nicht "
    "aufgenommen.",
])
story.append(codeblock(["#F*Unbenannt – Editor", "kMüller{TAB}", "kHauptstraße 1{+}2{ENTER}", "k{DOWN}", "k^s"]))
story.append(P("Die erste Zeile nennt das Fenster, in dem aufgezeichnet wurde. Zeilen mit <font name='Mono'>#</font> "
               "am Anfang sind Kommentare; wird das <font name='Mono'>#</font> gelöscht, entsteht daraus ein "
               "<font name='Mono'>F</font>-Befehl, der beim Abspielen auf dieses Fenster wartet.", small))
story.append(box(["Mausklicks und Pausen werden <b>nicht</b> aufgenommen. Beim Abspielen gilt nach jeder Zeile "
                  "die „Wartezeit bei k“. Anschließend lassen sich feste Werte im Script durch Spaltenbefehle "
                  "(z.B. <font name='Mono'>S0</font>) ersetzen und Fensterbefehle ergänzen."], title="Hinweis"))

# 7
story.append(P("7  Befehlsübersicht", h1))
story.append(P("Tastatur und Tabellenwerte", h2))
story.append(table([
    ["Befehl", "Wirkung", "Beispiel"],
    ["K", "Tasten senden (Tasten-Codes siehe Kapitel 8).", "KHallo Welt<br/>K{TAB}{TAB}"],
    ["k", "wie K, danach Pause „Wartezeit bei k“.", "k{DOWN}"],
    ["S", "Inhalt einer Spalte der aktuellen Zeile senden. Ein „+“ im Inhalt wird als Zeichen gesendet.", "S2"],
    ["s", "wie S, aber ohne Sonderbehandlung von „+“ (Inhalt wird als Tasten-Code gelesen).", "s2"],
    ["A", "Spalte senden; ist sie leer, stattdessen den Ersatztext.<br/>A[Spalte 2-stellig][Ersatztext]", "A02ist leer"],
    ["V", "Wert einer festen Zelle senden: V[Zeile][Spalte], je 2-stellig. Die aktuelle Zeile bleibt.", "V0502"],
    ["J", "Tasten so oft senden, wie die Zahl in der Spalte angibt; nach jeder Wiederholung „Wartezeit bei k“."
          "<br/>J[Spalte 2-stellig][Tasten]", "J01{F7}"],
    ["Q", "Interne Variable (00–99) mit Text belegen.<br/>Q[Nr 2-stellig][Text]", "Q03Hallo"],
    ["D", "Interne Variable als Tastatureingabe senden.", "D03"],
], [18, 110, 42], code_cols=(0, 2)))

story.append(P("Bedingungen", h2))
story.append(P("Aufbau: <font name='Mono'>Befehl + Spalte (2-stellig) + Relation + Vergleichswert</font>. "
               "Relationen: <font name='Mono'>&gt;</font> größer, <font name='Mono'>&lt;</font> kleiner, "
               "<font name='Mono'>=</font> gleich, <font name='Mono'>!</font> oder <font name='Mono'>&lt;&gt;</font> ungleich."))
story.append(table([
    ["Befehl", "Wirkung", "Beispiel"],
    ["x", "Textvergleich. Nicht erfüllt: <b>der Rest des Scripts entfällt für diese Tabellenzeile</b>, "
          "es geht mit der nächsten Zeile weiter.", "x02&gt;\"\"<br/>x03=CHEM"],
    ["X", "wie x, aber Zahlenvergleich.", "X02&gt;0.3"],
    ["q", "Vergleich mit einer internen Variablen: q[Spalte][Relation][Variablen-Nr].", "q02=01"],
    ["y", "Textvergleich. Nicht erfüllt: <b>nur die nächste Scriptzeile</b> wird übersprungen.", "y03!DIM"],
    ["Y", "wie y, aber Zahlenvergleich.", "Y04&gt;10"],
], [18, 110, 42], code_cols=(0, 2)))

story.append(P("Fenster, Programme, Pausen", h2))
story.append(table([
    ["Befehl", "Wirkung", "Beispiel"],
    ["W / w", "Auto-Fokus auf das Fenster, dessen Titel den Text enthält (ohne Warten). Gibt es kein "
              "solches Fenster, stoppt das Script.", "WRechner"],
    ["F", "Warten, bis ein Fenster mit <b>genau</b> diesem Titel erscheint, und es aktivieren "
          "(Parameter „Wartezeit/Versuche bei F“).", "FRechner"],
    ["f", "Warten, bis ein Fenster erscheint, dessen Titel den Text <b>enthält</b>, und es aktivieren.", "fechner"],
    ["C / c", "Warten, bis das zuletzt mit F/f gefundene Fenster wieder geschlossen ist.", "C"],
    ["R", "Programm starten.", "Rcalc.exe"],
    ["P / p", "Pause in Sekunden.", "P0.5"],
], [18, 110, 42], code_cols=(0, 2)))

story.append(P("Ablaufsteuerung", h2))
story.append(table([
    ["Befehl", "Wirkung", "Beispiel"],
    [":", "Sprungmarke.", ":Ziel1"],
    ["G", "Zur Sprungmarke springen.", "GZiel1"],
    ["Z", "Aktuelle Tabellenzeile setzen (Z4) oder vorrücken (Z+2). Nach dem Durchlauf geht es wie immer "
          "eine Zeile weiter.", "Z4<br/>Z+2"],
    ["N", "Abbruch mit Meldung, sobald die aktuelle Tabellenzeile größer als N ist.", "N32"],
    ["H / h", "Haltepunkt: die Ausführung stoppt hier; die aktuelle Zeile bleibt stehen.", "H"],
    ["'", "Kommentar. Sonderfall <font name='Mono'>'INCLUDE &lt;Datei&gt;</font> (siehe Kapitel 6).", "'Test"],
], [18, 110, 42], code_cols=(0, 2)))
story.append(P("Mausbefehle M und m: siehe Kapitel 9.", small))

# 8
story.append(P("8  Tasten-Codes", h1))
story.append(P("In K-, k-, J- und A-Befehlen werden Sondertasten in geschweiften Klammern geschrieben. "
               "Die Schreibweise entspricht dem bisherigen Programm."))
story.append(table([
    ["Code", "Taste", "Code", "Taste"],
    ["{ENTER} oder ~", "Enter", "{TAB}", "Tabulator"],
    ["{ESC}", "Escape", "{BS}", "Rücktaste"],
    ["{DEL}", "Entf", "{INSERT} / {INS}", "Einfg"],
    ["{HOME}", "Pos1", "{END}", "Ende"],
    ["{PGUP}", "Bild ↑", "{PGDN}", "Bild ↓"],
    ["{LEFT} {RIGHT}", "Pfeil links/rechts", "{UP} {DOWN}", "Pfeil hoch/runter"],
    ["{F1} … {F16}", "Funktionstasten", "{LEFT 3}", "Taste 3× drücken"],
], [42, 43, 42, 43], code_cols=(0, 2)))
story.append(Spacer(1, 8))
story.append(table([
    ["Zeichen", "Bedeutung", "Beispiel"],
    ["+", "Shift für die nächste Taste", "+a → A,  +{TAB} → Shift+Tab"],
    ["^", "Strg für die nächste Taste", "^c → Strg+C,  ^{F3}"],
    ["%", "Alt für die nächste Taste", "%{F4} → Alt+F4"],
    ["( )", "Gruppe: Umschalttaste gilt für mehrere Tasten", "+(abc) → ABC"],
    ["{+} {^} {%} {~}", "das Zeichen selbst senden", "3{+}4 → 3+4"],
    ["{(} {)} {{} {}}", "Klammern als Zeichen senden", "{{}x{}} → {x}"],
], [32, 70, 68], code_cols=(0, 2)))
story.append(box(["Umlaute und Sonderzeichen (ä, ö, ü, ß, €, @ …) werden direkt eingetippt. Zeichen, die es "
                  "auf dem Tastaturlayout nicht gibt, werden als Unicode-Zeichen gesendet."], title="Hinweis"))

# 9
story.append(P("9  Mausbefehle", h1))
story.append(table([
    ["Befehl", "Wirkung", "Beispiel"],
    ["M", "Mausklick an der Bildschirmposition x/y (je 4-stellig).", "M0012/0123"],
    ["m", "Doppelklick an der Position.", "m0640/0480"],
], [18, 110, 42], code_cols=(0, 2)))
story.append(Spacer(1, 6))
story.append(P("<b>Position ermitteln:</b>"))
story += steps([
    "HS-Winfiller+ muss das aktive Fenster sein (z.B. mit „immer im Vordergrund“ neben das Zielprogramm legen).",
    "Den Mauszeiger auf die Zielstelle im anderen Programm bewegen.",
    "<b>Alt+M</b> drücken (oder Schaltfläche <b>M</b>). Die Position erscheint groß im Maus-Bereich und im Protokoll.",
    "„M-Befehl einfügen“ fügt eine neue Scriptzeile <font name='Mono'>Mxxxx/yyyy</font> ein. Ein Doppelklick "
    "auf die Position fügt nur <font name='Mono'>xxxx/yyyy</font> an der Cursorposition ein (z.B. hinter ein "
    "selbst getipptes <font name='Mono'>m</font>).",
])
story.append(box(["Die Koordinaten sind mit Scripts aus HS_WinFiller 1.x kompatibel – auch bei einer Windows-"
                  "Skalierung über 100 %. Mausbefehle hängen aber immer von Bildschirmauflösung und Fensterlage "
                  "ab; Tastaturbefehle sind meist zuverlässiger."], title="Hinweis"))

# 10
story.append(P("10  Parameter (Wartezeiten)", h1))
story.append(table([
    ["Parameter", "Bedeutung", "Standard"],
    ["Wartezeit bei Start", "Pause in Sekunden vor dem ersten Befehl, einmal je Klick auf „Zeilenweise“ bzw. "
                            "„als Schleife“ (ebenso vor einer Aufzeichnung). Zeit, um ins Zielprogramm zu "
                            "wechseln. Mit STOP abbrechbar.", "0"],
    ["Wartezeit bei k", "Pause in Sekunden nach jedem k-Befehl und jeder J-Wiederholung.", "0.3"],
    ["Wartezeit bei F", "Zusätzliche Pause, wenn das Fenster bei F nach der eingestellten Zahl an Versuchen "
                        "(und nach dem Doppelten) noch nicht da ist; dabei ertönt ein Signalton.", "0.5"],
    ["Versuche bei F", "Anzahl der Suchversuche (je ca. 20 ms) bis zur ersten Zusatzpause. Nach dem Dreifachen "
                       "wird abgebrochen.", "50"],
    ["Fehler melden", "Findet W, F oder f das gesuchte Fenster nicht, stoppt das Script immer (auch in "
                      "der Schleife). Mit Haken erscheint zusätzlich eine Meldung, ohne Haken steht der Grund "
                      "nur in Status und Protokoll.", "aus"],
], [36, 112, 22], code_cols=()))
story.append(P("Zahlen können mit Punkt oder Komma eingegeben werden (0.3 oder 0,3). Die Werte gelten ab dem "
               "nächsten Start eines Laufs.", small))

# 11
story.append(P("11  Abbrechen, Tastenkürzel, Protokoll", h1))
story.append(table([
    ["Taste", "Funktion"],
    ["Pause  oder  Strg+Alt+X", "<b>Not-Aus</b> – stoppt sofort, auch wenn ein anderes Programm im Vordergrund ist."],
    ["Alt+S / Schaltfläche STOP", "Stopp (wenn HS-Winfiller+ aktiv ist)."],
    ["Alt+Z", "Zeilenweise ausführen"],
    ["Alt+L", "als Schleife ausführen"],
    ["Alt+M", "Mausposition merken"],
    ["Alt+B", "Beenden"],
    ["Strg+O / Strg+S", "Script öffnen / speichern"],
], [55, 115], code_cols=()))
story.append(Spacer(1, 6))
story.append(P("Nach einem Stopp geht die aktuelle Zeile – wie bisher – eine Tabellenzeile weiter. Bei einem "
               "Haltepunkt (H) bleibt sie stehen. Das <b>Protokoll</b> zeigt jeden Befehl mit Uhrzeit sowie "
               "Meldungen wie „Fenster nicht gefunden“; mit „Speichern“ lässt es sich als Textdatei ablegen."))

# 12
story.append(PageBreak())
story.append(P("12  Beispiele", h1))
story.append(P("Datensätze in eine Eingabemaske übertragen", h2))
story.append(codeblock([
    "'INCLUDE C:\\Daten\\Artikel.txt",
    "fArtikelverwaltung",
    "K{ESC}",
    "K^n",
    "fNeuer Artikel",
    "P0.3",
    "S0",
    "K{TAB}{TAB}",
    "S1",
    "K{TAB}",
    "A02---",
    "K^s",
]))
story.append(P("Wartet auf das Fenster der Artikelverwaltung, legt mit Strg+N einen neuen Datensatz an, wartet auf die "
               "Maske „Neuer Artikel …“, "
               "trägt Spalte 0, 1 und 2 ein (Spalte 2 durch „---“ ersetzt, falls leer) und speichert mit Strg+S."))
story.append(P("Zeilen überspringen und verzweigen", h2))
story.append(codeblock([
    "x05=kg           nur Zeilen mit Einheit 'kg' bearbeiten",
    "S0",
    "K{TAB}",
    "Y03>10           nächste Zeile nur, wenn Spalte 3 > 10",
    "K{F8}",
    "GEnde",
    "KNie ausgeführt",
    ":Ende",
    "K{ENTER}",
]))
story.append(P("(Die Erläuterungen rechts gehören nicht ins Script.)", small))
story.append(P("Reine Tastenfolge ohne Datentabelle", h2))
story.append(codeblock(["P5", "k2,1{ENTER}", "k{DOWN}", "k{DOWN}", "k2{ENTER}"]))
story.append(P("Ohne geladene Tabelle läuft das Script einmal durch. Mit „Wartezeit bei Start“ statt "
               "<font name='Mono'>P5</font> lässt sich die erste Pause auch ohne Scriptänderung einstellen."))

# 13
story.append(P("13  Hinweise und Fehlerbehebung", h1))
story.append(table([
    ["Problem", "Ursache / Abhilfe"],
    ["Es kommen keine Tasten im Zielprogramm an.",
     "Das Zielprogramm war nicht im Vordergrund: Fensterbefehl (f/F/W) an den Anfang setzen oder "
     "„Wartezeit bei Start“ verwenden und rechtzeitig ins Zielprogramm klicken."],
    ["Meldung „Tasten konnten nicht gesendet werden“.",
     "Das Zielprogramm läuft mit Administratorrechten. HS-Winfiller+ dann ebenfalls „Als Administrator "
     "ausführen“."],
    ["Eingaben landen in falschen Feldern oder werden verschluckt.",
     "Das Zielprogramm ist zu langsam: k statt K verwenden und „Wartezeit bei k“ erhöhen oder P-Pausen "
     "einfügen, besonders nach Enter und Maskenwechseln."],
    ["„Fenster nicht gefunden“.",
     "Fenstertitel prüfen: F verlangt den exakten Titel, f nur einen Teil davon. „Versuche bei F“ erhöhen, "
     "wenn sich das Fenster langsam öffnet."],
    ["„Sprungmarke … nicht gefunden“.", "Zu G gehört eine Zeile :Name mit genau gleicher Schreibweise."],
    ["„Letzte Zeile der Tabelle wurde abgearbeitet“.",
     "Die aktuelle Zeile steht hinter dem Tabellenende: über „Gehe zu Zeile“ oder Klick in die Tabelle neu "
     "setzen."],
    ["Mausklick trifft daneben.",
     "Position mit Alt+M neu ermitteln; Fensterlage und Bildschirmauflösung müssen dieselben sein wie bei "
     "der Aufnahme."],
], [58, 112], code_cols=()))

# 14
story.append(P("14  Unterschiede zur Version 1.x", h1))
story.append(P("Bestehende Scripts laufen weiter. Folgende Fehler des alten Programms wurden korrigiert:"))
story += bullets([
    "<font name='Mono'>J</font> wiederholt jetzt <b>genau n-mal</b> (bisher n+1-mal), und die Tasten beginnen "
    "korrekt nach der zweistelligen Spaltennummer.",
    "<font name='Mono'>Q</font> speichert den Text korrekt nach der zweistelligen Variablennummer.",
    "<font name='Mono'>S</font> sendet <b>jedes</b> „+“ einer Zelle als Zeichen (bisher nur das erste).",
    "In Bedingungen wird <font name='Mono'>&lt;&gt;</font> wie dokumentiert als „ungleich“ erkannt.",
    "<font name='Mono'>f</font> aktiviert zuverlässig das gefundene Fenster.",
    "„Wartezeit bei F“ wird tatsächlich verwendet.",
    "Beim Speichern der Datentabelle entsteht keine zusätzliche leere Spalte mehr.",
])
story.append(P("Entfallen ist der Startparameter <font name='Mono'>-min</font>. Neu sind unter anderem: "
               "Tastatur-Aufzeichnung, Not-Aus per Tastatur, Protokoll, Hervorhebung der aktuellen Scriptzeile, Excel-Import für "
               "<font name='Mono'>.xlsx</font>, „Wartezeit bei Start“, Hell-/Dunkel-Darstellung, weitere "
               "Funktionstasten in den Tasten-Codes und Unterstützung hoher Bildschirmauflösungen."))

doc = SimpleDocTemplate(str(DOCS / "HS-Winfiller+_Anleitung.pdf"), pagesize=A4,
                        leftMargin=20 * mm, rightMargin=20 * mm, topMargin=20 * mm, bottomMargin=18 * mm,
                        title="HS-Winfiller+ – Programm-Anleitung", author="HubeSoft",
                        subject=f"Tastatur-Makro-Abspieler, Version {VERSION}")
doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
print("ok", DOCS / "HS-Winfiller+_Anleitung.pdf")
