"""Texte der Anleitung: Deutsch."""

T = {
    "datei": "HS-Winfiller+_Anleitung.pdf",
    "titel": "Programm-Anleitung",
    "untertitel": "Tastatur-Makro-Abspieler",
    "seite": "Seite",
    "inhalt": "Inhalt",
    "tipp": "Tipp",
    "hinweis": "Hinweis",
    "kapitel": [
        "Was ist HS-Winfiller+?", "Start und Einstellungen", "Die Oberfläche", "Schnellstart: ein Script ausführen",
        "Die Datentabelle", "Das Befehlsscript", "Befehlsübersicht", "Tasten-Codes", "Mausbefehle",
        "Parameter (Wartezeiten)", "Abbrechen, Tastenkürzel, Protokoll", "Beispiele",
        "Hinweise und Fehlerbehebung", "Unterschiede zur Version 1.x",
    ],

    # 1
    "was_1": "HS-Winfiller+ überträgt Daten aus einer Tabelle automatisch in die Eingabemasken anderer "
             "Windows-Programme, zum Beispiel einer Artikel- oder Kundenverwaltung. Dazu tippt es die Werte so ein, "
             "als säße jemand an der Tastatur: Feldinhalt, Tabulator, nächster Feldinhalt, Enter …",
    "was_2": "Zwei Dateien steuern den Ablauf:",
    "was_dateien": [
        "<b>Datentabelle</b> – eine Tab-getrennte Textdatei (<font name='Mono'>.txt</font> oder "
        "<font name='Mono'>.dat</font>), z.B. als „Text (Tabstopp-getrennt)“ aus Excel gespeichert, oder eine "
        "direkt importierte Excel-Datei. Jede Zeile ist ein Datensatz.",
        "<b>Befehlsscript</b> (<font name='Mono'>.fil</font>) – legt Zeile für Zeile fest, was eingegeben wird: "
        "welche Spalte, welche Tasten, auf welches Fenster gewartet wird usw.",
    ],
    "was_3": "Das Script wird für <b>jede Tabellenzeile einmal</b> von oben nach unten abgearbeitet – entweder für "
             "eine einzelne Zeile („Zeilenweise“) oder automatisch für alle folgenden Zeilen („als Schleife“).",
    "was_kasten": "HS-Winfiller+ ist der Nachfolger des VB6-Programms <b>HS_WinFiller 1.x</b>. Vorhandene "
                  "<font name='Mono'>.fil</font>-Scripts und Datendateien können unverändert weiterverwendet werden.",

    # 2
    "start": [
        "Das Programm besteht aus einer einzigen Datei <font name='Mono'>HS-Winfiller+.exe</font>. Eine Installation "
        "ist nicht nötig; die Datei kann in einen beliebigen Ordner kopiert und per Doppelklick gestartet werden.",
        "Voraussetzung: Windows 10 oder 11 (64 Bit). Weitere Software (.NET, VB-Runtime, OCX) wird nicht benötigt.",
        "<b>Sprache:</b> Deutsch, Englisch, Spanisch und Französisch. Beim ersten Start gilt die Anzeigesprache von "
        "Windows (bei anderen Sprachen Englisch). Umschalten über die Schaltfläche mit der <b>Weltkugel</b> oben "
        "rechts; die Oberfläche wechselt sofort. „Wie Windows“ folgt wieder der Windows-Sprache.",
        "Beim Start werden das zuletzt benutzte Script und die zuletzt benutzte Datentabelle automatisch geladen.",
        "Optional kann ein Script beim Aufruf übergeben werden: "
        "<font name='Mono'>HS-Winfiller+.exe \"C:\\Scripts\\Beispiel.fil\"</font>. Mit "
        "<font name='Mono'>/lang:de</font>, <font name='Mono'>en</font>, <font name='Mono'>es</font> oder "
        "<font name='Mono'>fr</font> lässt sich die Sprache für diesen einen Start festlegen.",
        "Alle Einstellungen (Wartezeiten, zuletzt benutzte Dateien, Sprache, Darstellung, „immer im Vordergrund“) "
        "werden beim Beenden in der Registry unter "
        "<font name='Mono'>HKEY_CURRENT_USER\\Software\\HS-Winfiller+</font> gespeichert.",
        "Beim allerersten Start übernimmt HS-Winfiller+ die zuletzt benutzten Dateien aus dem alten Programm "
        "HS_WinFiller 1.x, falls vorhanden.",
    ],

    # 3
    "kopf_bereiche": ["Nr.", "Bereich", "Funktion"],
    "bereiche": [
        ("Befehlsleiste", "Script öffnen/speichern, Datentabelle öffnen/speichern, Excel-Import. Rechts: Sprache "
                          "(Weltkugel), Darstellung (System, Hell, Dunkel) und Hilfe mit der vollständigen Befehlsliste."),
        ("Maus-Position", "Schaltfläche <b>M</b> (Alt+M) merkt die aktuelle Mausposition für Mausbefehle; "
                          "„aktuell“ zeigt die Position laufend an (siehe Kapitel 9)."),
        ("Datentabelle", "Die geladenen Daten. Spaltenköpfe sind die Spaltennummern (ab 0), links die "
                         "Zeilennummern (ab 1). Die markierte Zeile ist die aktuelle Zeile."),
        ("Tasten-Codes", "Ein Klick fügt den Code an der Cursorposition im Script ein, z.B. "
                         "<font name='Mono'>{TAB}</font>. Orange: Umschalttasten Shift, Strg, Alt."),
        ("Präfix-Hinweise", "Kurzübersicht der wichtigsten Befehle."),
        ("Parameter", "Wartezeit bei Start, Wartezeit bei k, Wartezeit bei F, Versuche bei F, Fehler melden "
                      "(siehe Kapitel 10)."),
        ("Befehlsscript", "Editor mit Zeilennummern; Befehle sind farbig hervorgehoben. Während der "
                          "Ausführung ist die aktuelle Scriptzeile gelb hinterlegt."),
        ("Protokoll", "Jeder ausgeführte Befehl mit Uhrzeit, dazu Meldungen. Kann gelöscht und gespeichert werden."),
        ("Ausführen", "<b>Zeilenweise</b> (Alt+Z), <b>als Schleife</b> (Alt+L), <b>STOP</b> (Alt+S), "
                      "<b>Aufzeichnen</b> (Kapitel 6), „immer im Vordergrund“."),
        ("Status", "Aktuelle Zeile/Spalte und Anzahl der Tabellenzeilen; „Gehe zu Zeile“ setzt die aktuelle "
                   "Zeile. Ganz rechts: Beenden (Alt+B)."),
    ],

    # 4
    "schnell": [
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
    ],
    "schnell_tipp": "Nach jedem Scriptdurchlauf springt die aktuelle Zeile automatisch eine Tabellenzeile weiter. "
                    "„Zeilenweise“ kann also wiederholt geklickt werden, um Zeile für Zeile vorzugehen.",
    "schnell_ohne": "Ist <b>keine</b> Datentabelle geladen, läuft das Script trotzdem einmal durch "
                    "(Spaltenbefehle liefern dann leere Werte). So lassen sich auch reine Tastenfolgen abspielen.",

    # 5
    "daten": [
        "<b>Format:</b> Textdatei, Spalten durch Tabulator getrennt, Zeichensatz Windows (ANSI). Die Anzahl der "
        "Spalten ergibt sich aus der ersten nicht leeren Zeile. Leere Zeilen werden beim Laden übersprungen.",
        "<b>Excel-Import:</b> Liest das erste Tabellenblatt einer <font name='Mono'>.xlsx</font>- oder "
        "<font name='Mono'>.xls</font>-Datei. Anschließend wird angeboten, die Tabelle als Textdatei neben der "
        "Excel-Datei zu speichern. Excel selbst muss nicht installiert sein.",
        "Zahlen, Datumswerte und Wahrheitswerte aus Excel werden so geschrieben, wie es der "
        "<b>Regionseinstellung von Windows</b> entspricht – unabhängig von der gewählten Programmsprache.",
        "<b>Spalten</b> werden ab <b>0</b> gezählt (erste Spalte = 0), <b>Zeilen</b> ab <b>1</b>.",
        "<b>Bearbeiten:</b> Doppelklick (oder F2) auf eine Zelle, Wert ändern, Enter. Geänderte Tabellen sind "
        "mit * markiert; beim Beenden wird gefragt, ob gespeichert werden soll.",
        "<b>Aktuelle Zeile:</b> Klick auf eine Zeile oder „Gehe zu Zeile“. Ein Klick auf eine Zelle setzt "
        "auch die aktuelle Spalte.",
    ],

    # 6
    "script_1": "Jede Zeile des Scripts ist ein Befehl. Das <b>erste Zeichen</b> bestimmt den Befehl, der Rest "
                "der Zeile ist der Wert dazu. <b>Groß- und Kleinschreibung wird unterschieden</b> – "
                "<font name='Mono'>K</font> und <font name='Mono'>k</font> sind verschiedene Befehle.",
    "code_einstieg": [
        "'Kommentar: diese Zeile wird nicht ausgeführt",
        "fArtikel           warte auf ein Fenster, dessen Titel 'Artikel' enthält",
        "S0                 Inhalt von Spalte 0 eintippen",
        "K{TAB}             Tabulator drücken",
        "S1                 Inhalt von Spalte 1 eintippen",
        "K{ENTER}           Enter drücken",
    ],
    "rechts_erklaerung": "(Die Erläuterungen rechts dienen nur der Erklärung und gehören nicht ins Script.)",
    "script_regeln": [
        "Leere Zeilen und unbekannte Befehle werden übersprungen.",
        "Mit <font name='Mono'>'INCLUDE C:\\Pfad\\daten.txt</font> wird festgelegt, welche Datentabelle zum Script "
        "gehört; sie wird beim Öffnen des Scripts mitgeladen. Ein relativer Pfad (z.B. "
        "<font name='Mono'>'INCLUDE daten.txt</font> oder <font name='Mono'>'INCLUDE ..\\Daten\\daten.txt</font>) "
        "gilt ab dem Ordner, in dem das Script liegt.",
        "Bei Spaltennummern, Variablennummern usw. gilt: wo „2 Stellen“ angegeben ist, immer zweistellig "
        "schreiben, z.B. <font name='Mono'>A03</font> für Spalte 3.",
        "Die Befehlsbuchstaben sind in allen Sprachen gleich; ein Script läuft unabhängig von der Programmsprache.",
    ],
    "aufz_titel": "Script per Aufzeichnung erstellen",
    "aufz_1": "Statt die Tasten von Hand einzutragen, können Tastatureingaben im Zielprogramm aufgezeichnet "
              "werden. Sie erscheinen live als <font name='Mono'>k</font>-Zeilen im Befehlsscript.",
    "aufz_schritte": [
        "Den Cursor im Script in die Zeile setzen, <b>hinter</b> der die Aufzeichnung eingefügt werden soll "
        "(steht er in einer leeren Zeile, wird dort begonnen).",
        "<b>Aufzeichnen</b> klicken. Während der „Wartezeit bei Start“ ins Zielprogramm wechseln. Unter den "
        "Befehlserklärungen erscheint rot blinkend „Aufzeichnung läuft“.",
        "Im Zielprogramm wie gewohnt tippen. Jede Sondertaste (Tab, Enter, Pfeile, Pos1, Ende, Rück, Entf, Esc, "
        "F-Tasten …) und jede Strg-/Alt-Kombination schließt die Scriptzeile ab.",
        "<b>Ende:</b> dreimal hintereinander <b>Strg</b> drücken (oder STOP). Die Strg-Drücke werden nicht "
        "aufgenommen.",
    ],
    "code_aufzeichnung": ["#F*Unbenannt – Editor", "kMüller{TAB}", "kHauptstraße 1{+}2{ENTER}", "k{DOWN}", "k^s"],
    "aufz_2": "Die erste Zeile nennt das Fenster, in dem aufgezeichnet wurde. Zeilen mit <font name='Mono'>#</font> "
              "am Anfang sind Kommentare; wird das <font name='Mono'>#</font> gelöscht, entsteht daraus ein "
              "<font name='Mono'>F</font>-Befehl, der beim Abspielen auf dieses Fenster wartet.",
    "aufz_kasten": "Mausklicks und Pausen werden <b>nicht</b> aufgenommen. Beim Abspielen gilt nach jeder Zeile "
                   "die „Wartezeit bei k“. Anschließend lassen sich feste Werte im Script durch Spaltenbefehle "
                   "(z.B. <font name='Mono'>S0</font>) ersetzen und Fensterbefehle ergänzen.",

    # 7
    "kopf_befehl": ["Befehl", "Wirkung", "Beispiel"],
    "bef_tastatur": "Tastatur und Tabellenwerte",
    "tab_tastatur": [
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
    ],
    "bef_bedingungen": "Bedingungen",
    "bedingungen_1": "Aufbau: <font name='Mono'>Befehl + Spalte (2-stellig) + Relation + Vergleichswert</font>. "
                     "Relationen: <font name='Mono'>&gt;</font> größer, <font name='Mono'>&lt;</font> kleiner, "
                     "<font name='Mono'>=</font> gleich, <font name='Mono'>!</font> oder "
                     "<font name='Mono'>&lt;&gt;</font> ungleich.",
    "tab_bedingungen": [
        ["x", "Textvergleich. Nicht erfüllt: <b>der Rest des Scripts entfällt für diese Tabellenzeile</b>, "
              "es geht mit der nächsten Zeile weiter.", "x02&gt;\"\"<br/>x03=CHEM"],
        ["X", "wie x, aber Zahlenvergleich.", "X02&gt;0.3"],
        ["q", "Vergleich mit einer internen Variablen: q[Spalte][Relation][Variablen-Nr].", "q02=01"],
        ["y", "Textvergleich. Nicht erfüllt: <b>nur die nächste Scriptzeile</b> wird übersprungen.", "y03!DIM"],
        ["Y", "wie y, aber Zahlenvergleich.", "Y04&gt;10"],
    ],
    "bef_fenster": "Fenster, Programme, Pausen",
    "tab_fenster": [
        ["W / w", "Auto-Fokus auf das Fenster, dessen Titel den Text enthält (ohne Warten). Gibt es kein "
                  "solches Fenster, stoppt das Script.", "WRechner"],
        ["F", "Warten, bis ein Fenster mit <b>genau</b> diesem Titel erscheint, und es aktivieren "
              "(Parameter „Wartezeit/Versuche bei F“).", "FRechner"],
        ["f", "Warten, bis ein Fenster erscheint, dessen Titel den Text <b>enthält</b>, und es aktivieren.", "fechner"],
        ["C / c", "Warten, bis das zuletzt mit F/f gefundene Fenster wieder geschlossen ist.", "C"],
        ["R", "Programm starten.", "Rcalc.exe"],
        ["P / p", "Pause in Sekunden.", "P0.5"],
    ],
    "bef_ablauf": "Ablaufsteuerung",
    "tab_ablauf": [
        [":", "Sprungmarke.", ":Ziel1"],
        ["G", "Zur Sprungmarke springen.", "GZiel1"],
        ["Z", "Aktuelle Tabellenzeile setzen (Z4) oder vorrücken (Z+2). Nach dem Durchlauf geht es wie immer "
              "eine Zeile weiter.", "Z4<br/>Z+2"],
        ["N", "Abbruch mit Meldung, sobald die aktuelle Tabellenzeile größer als N ist.", "N32"],
        ["H / h", "Haltepunkt: die Ausführung stoppt hier; die aktuelle Zeile bleibt stehen.", "H"],
        ["'", "Kommentar. Sonderfall <font name='Mono'>'INCLUDE &lt;Datei&gt;</font> (siehe Kapitel 6).", "'Test"],
    ],
    "bef_maus_verweis": "Mausbefehle M und m: siehe Kapitel 9.",

    # 8
    "tasten_1": "In K-, k-, J- und A-Befehlen werden Sondertasten in geschweiften Klammern geschrieben. "
                "Die Schreibweise entspricht dem bisherigen Programm.",
    "kopf_code": ["Code", "Taste", "Code", "Taste"],
    "tab_codes": [
        ["{ENTER} oder ~", "Enter", "{TAB}", "Tabulator"],
        ["{ESC}", "Escape", "{BS}", "Rücktaste"],
        ["{DEL}", "Entf", "{INSERT} / {INS}", "Einfg"],
        ["{HOME}", "Pos1", "{END}", "Ende"],
        ["{PGUP}", "Bild ↑", "{PGDN}", "Bild ↓"],
        ["{LEFT} {RIGHT}", "Pfeil links/rechts", "{UP} {DOWN}", "Pfeil hoch/runter"],
        ["{F1} … {F16}", "Funktionstasten", "{LEFT 3}", "Taste 3× drücken"],
    ],
    "kopf_zeichen": ["Zeichen", "Bedeutung", "Beispiel"],
    "tab_zeichen": [
        ["+", "Shift für die nächste Taste", "+a → A,  +{TAB} → Shift+Tab"],
        ["^", "Strg für die nächste Taste", "^c → Strg+C,  ^{F3}"],
        ["%", "Alt für die nächste Taste", "%{F4} → Alt+F4"],
        ["( )", "Gruppe: Umschalttaste gilt für mehrere Tasten", "+(abc) → ABC"],
        ["{+} {^} {%} {~}", "das Zeichen selbst senden", "3{+}4 → 3+4"],
        ["{(} {)} {{} {}}", "Klammern als Zeichen senden", "{{}x{}} → {x}"],
    ],
    "tasten_kasten": "Umlaute und Sonderzeichen (ä, ö, ü, ß, €, @ …) werden direkt eingetippt. Zeichen, die es "
                     "auf dem Tastaturlayout nicht gibt, werden als Unicode-Zeichen gesendet.",

    # 9
    "tab_maus": [
        ["M", "Mausklick an der Bildschirmposition x/y (je 4-stellig).", "M0012/0123"],
        ["m", "Doppelklick an der Position.", "m0640/0480"],
    ],
    "maus_titel": "<b>Position ermitteln:</b>",
    "maus_schritte": [
        "HS-Winfiller+ muss das aktive Fenster sein (z.B. mit „immer im Vordergrund“ neben das Zielprogramm legen).",
        "Den Mauszeiger auf die Zielstelle im anderen Programm bewegen.",
        "<b>Alt+M</b> drücken (oder Schaltfläche <b>M</b>). Die Position erscheint groß im Maus-Bereich und im Protokoll.",
        "„M-Befehl einfügen“ fügt eine neue Scriptzeile <font name='Mono'>Mxxxx/yyyy</font> ein. Ein Doppelklick "
        "auf die Position fügt nur <font name='Mono'>xxxx/yyyy</font> an der Cursorposition ein (z.B. hinter ein "
        "selbst getipptes <font name='Mono'>m</font>).",
    ],
    "maus_kasten": "Die Koordinaten sind mit Scripts aus HS_WinFiller 1.x kompatibel – auch bei einer Windows-"
                   "Skalierung über 100 %. Mausbefehle hängen aber immer von Bildschirmauflösung und Fensterlage "
                   "ab; Tastaturbefehle sind meist zuverlässiger.",

    # 10
    "kopf_parameter": ["Parameter", "Bedeutung", "Standard"],
    "tab_parameter": [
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
    ],
    "parameter_1": "Zahlen können mit Punkt oder Komma eingegeben werden (0.3 oder 0,3). Die Werte gelten ab dem "
                   "nächsten Start eines Laufs.",

    # 11
    "kopf_tasten": ["Taste", "Funktion"],
    "tab_kuerzel": [
        ["Pause  oder  Strg+Alt+X", "<b>Not-Aus</b> – stoppt sofort, auch wenn ein anderes Programm im Vordergrund ist."],
        ["Alt+S / Schaltfläche STOP", "Stopp (wenn HS-Winfiller+ aktiv ist)."],
        ["Alt+Z", "Zeilenweise ausführen"],
        ["Alt+L", "als Schleife ausführen"],
        ["Alt+M", "Mausposition merken"],
        ["Alt+B", "Beenden"],
        ["Strg+O / Strg+S", "Script öffnen / speichern"],
    ],
    "abbruch_1": "Nach einem Stopp geht die aktuelle Zeile – wie bisher – eine Tabellenzeile weiter. Bei einem "
                 "Haltepunkt (H) bleibt sie stehen. Das <b>Protokoll</b> zeigt jeden Befehl mit Uhrzeit sowie "
                 "Meldungen wie „Fenster nicht gefunden“; mit „Speichern“ lässt es sich als Textdatei ablegen.",

    # 12
    "bsp1_titel": "Datensätze in eine Eingabemaske übertragen",
    "code_bsp1": [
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
    ],
    "bsp1_text": "Wartet auf das Fenster der Artikelverwaltung, legt mit Strg+N einen neuen Datensatz an, wartet auf "
                 "die Maske „Neuer Artikel …“, trägt Spalte 0, 1 und 2 ein (Spalte 2 durch „---“ ersetzt, falls leer) "
                 "und speichert mit Strg+S.",
    "bsp2_titel": "Zeilen überspringen und verzweigen",
    "code_bsp2": [
        "x05=kg           nur Zeilen mit Einheit 'kg' bearbeiten",
        "S0",
        "K{TAB}",
        "Y03>10           nächste Zeile nur, wenn Spalte 3 > 10",
        "K{F8}",
        "GEnde",
        "KNie ausgeführt",
        ":Ende",
        "K{ENTER}",
    ],
    "bsp2_text": "(Die Erläuterungen rechts gehören nicht ins Script.)",
    "bsp3_titel": "Reine Tastenfolge ohne Datentabelle",
    "code_bsp3": ["P5", "k2,1{ENTER}", "k{DOWN}", "k{DOWN}", "k2{ENTER}"],
    "bsp3_text": "Ohne geladene Tabelle läuft das Script einmal durch. Mit „Wartezeit bei Start“ statt "
                 "<font name='Mono'>P5</font> lässt sich die erste Pause auch ohne Scriptänderung einstellen.",

    # 13
    "kopf_problem": ["Problem", "Ursache / Abhilfe"],
    "tab_probleme": [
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
    ],

    # 14
    "alt_1": "Bestehende Scripts laufen weiter. Folgende Fehler des alten Programms wurden korrigiert:",
    "alt_fehler": [
        "<font name='Mono'>J</font> wiederholt jetzt <b>genau n-mal</b> (bisher n+1-mal), und die Tasten beginnen "
        "korrekt nach der zweistelligen Spaltennummer.",
        "<font name='Mono'>Q</font> speichert den Text korrekt nach der zweistelligen Variablennummer.",
        "<font name='Mono'>S</font> sendet <b>jedes</b> „+“ einer Zelle als Zeichen (bisher nur das erste).",
        "In Bedingungen wird <font name='Mono'>&lt;&gt;</font> wie dokumentiert als „ungleich“ erkannt.",
        "<font name='Mono'>f</font> aktiviert zuverlässig das gefundene Fenster.",
        "„Wartezeit bei F“ wird tatsächlich verwendet.",
        "Beim Speichern der Datentabelle entsteht keine zusätzliche leere Spalte mehr.",
    ],
    "alt_2": "Entfallen ist der Startparameter <font name='Mono'>-min</font>. Neu sind unter anderem: "
             "Tastatur-Aufzeichnung, Not-Aus per Tastatur, Protokoll, Hervorhebung der aktuellen Scriptzeile, "
             "Excel-Import für <font name='Mono'>.xlsx</font>, „Wartezeit bei Start“, Hell-/Dunkel-Darstellung, "
             "eine Oberfläche in vier Sprachen, weitere Funktionstasten in den Tasten-Codes und Unterstützung hoher "
             "Bildschirmauflösungen.",
}
