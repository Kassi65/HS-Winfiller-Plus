"""Erzeugt die Programm-Anleitung als PDF, je Sprache eine Datei in docs/.

Aufruf (aus dem Repository-Wurzelverzeichnis):
    python tools/make-manual.py 4.1.350.646              alle Sprachen
    python tools/make-manual.py 4.1.350.646 de fr        nur diese Sprachen

Aufbau: diese Datei legt Gliederung und Reihenfolge fest, die Texte stehen in
tools/manual/<sprache>.py, Schriften und Bausteine in tools/manual/layout.py.
"""
import importlib
import re
import sys
from pathlib import Path

from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import Image, PageBreak, SimpleDocTemplate, Spacer

sys.path.insert(0, str(Path(__file__).resolve().parent))
from manual.layout import (BLUE, GREY, LINE, TEAL, TEXT, P, Screenshot, body, box, bullets,  # noqa: E402
                           codeblock, h1, h2, small, steps, table)

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
IMG = DOCS / "img"
SPRACHEN = ("de", "en", "es", "fr")

# Nummerierte Markierungen im Screenshot (1180 x 900). Die Punkte liegen in Lücken, die in allen
# Sprachen frei von Text sind.
MARKEN = {1: (500, 30), 2: (778, 120), 3: (560, 172), 4: (700, 298), 5: (95, 412),
          6: (815, 400), 7: (250, 620), 8: (790, 620), 9: (12, 806), 10: (750, 795)}


def geschuetzt(wert):
    """Französisch: geschützte Leerzeichen vor : ; ! ? und innerhalb von « »."""
    if isinstance(wert, str):
        return re.sub(r" ([:;!?»])", " \\1", wert).replace("« ", "« ")
    if isinstance(wert, list):
        return [geschuetzt(v) for v in wert]
    if isinstance(wert, tuple):
        return tuple(geschuetzt(v) for v in wert)
    return wert


def anleitung(sprache, version):
    T = dict(importlib.import_module(f"manual.{sprache}").T)
    if sprache == "fr":
        # Codezeilen bleiben, wie sie sind
        T = {k: v if k.startswith("code_") else geschuetzt(v) for k, v in T.items()}
    ziel = DOCS / T["datei"]
    kurz = version.rsplit(".", 2)[0]

    def on_page(canv, doc):
        canv.saveState()
        w, h = A4
        if doc.page > 1:
            canv.setFont("Segoe", 8)
            canv.setFillColor(GREY)
            canv.drawString(20 * mm, h - 12 * mm, f"HS-Winfiller+ {kurz} – {T['titel']}")
            canv.drawRightString(w - 20 * mm, h - 12 * mm, "HubeSoft")
            canv.setStrokeColor(LINE)
            canv.line(20 * mm, h - 13.5 * mm, w - 20 * mm, h - 13.5 * mm)
            canv.drawCentredString(w / 2, 10 * mm, f"{T['seite']} {doc.page}")
        canv.restoreState()

    def mitte(name, font, size, leading, farbe):
        return ParagraphStyle(name, fontName=font, fontSize=size, leading=leading, alignment=TA_CENTER, textColor=farbe)

    story = []

    def kapitel(nr):
        story.append(P(f"{nr}  {T['kapitel'][nr - 1]}", h1))

    def befehle(zeilen):
        story.append(table([T["kopf_befehl"]] + zeilen, [21, 107, 42], code_cols=(0, 2)))

    # Titelseite
    story += [Spacer(1, 45 * mm), Image(str(IMG / "icon.png"), 62 * mm, 62 * mm), Spacer(1, 12 * mm)]
    story.append(P("HS-Winfiller+", mitte("t", "Segoe-Semi", 34, 40, BLUE)))
    story.append(P(T["untertitel"], mitte("st", "Segoe", 15, 20, TEAL)))
    story.append(Spacer(1, 6 * mm))
    story.append(P(T["titel"], mitte("st2", "Segoe-Semi", 13, 18, TEXT)))
    story.append(Spacer(1, 50 * mm))
    story.append(P(f"Version {version}<br/>© HubeSoft 2000–2026", ParagraphStyle("v", parent=body, alignment=TA_CENTER, textColor=GREY)))
    story.append(PageBreak())

    # Inhalt
    story.append(P(T["inhalt"], h1))
    story += steps(T["kapitel"])
    story.append(PageBreak())

    kapitel(1)
    story.append(P(T["was_1"]))
    story.append(P(T["was_2"]))
    story += bullets(T["was_dateien"])
    story.append(P(T["was_3"]))
    story.append(box([T["was_kasten"]]))

    kapitel(2)
    story += bullets(T["start"])

    story.append(PageBreak())
    kapitel(3)
    story.append(Screenshot(IMG / f"hauptfenster_{sprache}.png", 155 * mm, MARKEN))
    story.append(Spacer(1, 8))
    story.append(table([T["kopf_bereiche"]] + [[str(n), a, f] for n, (a, f) in enumerate(T["bereiche"], 1)],
                       [12, 32, 126], code_cols=()))

    story.append(PageBreak())
    kapitel(4)
    story += steps(T["schnell"])
    story.append(box([T["schnell_tipp"]], title=T["tipp"]))
    story.append(box([T["schnell_ohne"]]))

    kapitel(5)
    story += bullets(T["daten"])

    kapitel(6)
    story.append(P(T["script_1"]))
    story.append(codeblock(T["code_einstieg"]))
    story.append(P(T["rechts_erklaerung"], small))
    story.append(Spacer(1, 6))
    story += bullets(T["script_regeln"])
    story.append(P(T["aufz_titel"], h2))
    story.append(P(T["aufz_1"]))
    story += steps(T["aufz_schritte"])
    story.append(codeblock(T["code_aufzeichnung"]))
    story.append(P(T["aufz_2"], small))
    story.append(box([T["aufz_kasten"]], title=T["hinweis"]))

    kapitel(7)
    story.append(P(T["bef_tastatur"], h2))
    befehle(T["tab_tastatur"])
    story.append(P(T["bef_bedingungen"], h2))
    story.append(P(T["bedingungen_1"]))
    befehle(T["tab_bedingungen"])
    story.append(P(T["bef_fenster"], h2))
    befehle(T["tab_fenster"])
    story.append(P(T["bef_ablauf"], h2))
    befehle(T["tab_ablauf"])
    story.append(P(T["bef_maus_verweis"], small))

    kapitel(8)
    story.append(P(T["tasten_1"]))
    story.append(table([T["kopf_code"]] + T["tab_codes"], [42, 43, 42, 43], code_cols=(0, 2)))
    story.append(Spacer(1, 8))
    story.append(table([T["kopf_zeichen"]] + T["tab_zeichen"], [32, 70, 68], code_cols=(0, 2)))
    story.append(box([T["tasten_kasten"]], title=T["hinweis"]))

    kapitel(9)
    befehle(T["tab_maus"])
    story.append(Spacer(1, 6))
    story.append(P(T["maus_titel"]))
    story += steps(T["maus_schritte"])
    story.append(box([T["maus_kasten"]], title=T["hinweis"]))

    kapitel(10)
    story.append(table([T["kopf_parameter"]] + T["tab_parameter"], [36, 112, 22], code_cols=()))
    story.append(P(T["parameter_1"], small))

    kapitel(11)
    story.append(table([T["kopf_tasten"]] + T["tab_kuerzel"], [55, 115], code_cols=()))
    story.append(Spacer(1, 6))
    story.append(P(T["abbruch_1"]))

    story.append(PageBreak())
    kapitel(12)
    story.append(P(T["bsp1_titel"], h2))
    story.append(codeblock(T["code_bsp1"]))
    story.append(P(T["bsp1_text"]))
    story.append(P(T["bsp2_titel"], h2))
    story.append(codeblock(T["code_bsp2"]))
    story.append(P(T["bsp2_text"], small))
    story.append(P(T["bsp3_titel"], h2))
    story.append(codeblock(T["code_bsp3"]))
    story.append(P(T["bsp3_text"]))

    kapitel(13)
    story.append(table([T["kopf_problem"]] + T["tab_probleme"], [58, 112], code_cols=()))

    kapitel(14)
    story.append(P(T["alt_1"]))
    story += bullets(T["alt_fehler"])
    story.append(P(T["alt_2"]))

    doc = SimpleDocTemplate(str(ziel), pagesize=A4,
                            leftMargin=20 * mm, rightMargin=20 * mm, topMargin=20 * mm, bottomMargin=18 * mm,
                            title=f"HS-Winfiller+ – {T['titel']}", author="HubeSoft", lang=sprache,
                            subject=f"{T['untertitel']}, Version {version}")
    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    print("ok", ziel)


if __name__ == "__main__":
    fassung = sys.argv[1] if len(sys.argv) > 1 else "4.1"
    for s in sys.argv[2:] or SPRACHEN:
        anleitung(s, fassung)
