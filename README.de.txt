HS-Winfiller+  –  Tastatur-Makro-Abspieler
Version 4.1                                   © HubeSoft 2000-2026
====================================================================
English: README.txt   Español: README.es.txt   Français: README.fr.txt

WAS IST DAS?
HS-Winfiller+ trägt Daten aus einer Tab-getrennten Tabelle (oder einer
Excel-Datei) automatisch in die Eingabemasken anderer Windows-Programme
ein. Gesteuert wird das über ein Befehlsscript (*.fil), das für jede
Tabellenzeile einmal abgearbeitet wird.
Nachfolger von HS_WinFiller 1.x – vorhandene .fil-Scripts und
Datendateien laufen unverändert weiter.

DATEIEN
  HS-Winfiller+.exe              das Programm (portabel, eine Datei)
  HS-Winfiller+_Anleitung.pdf    ausführliche Anleitung mit allen Befehlen
  HS-Winfiller+_Manual.pdf       dieselbe Anleitung auf Englisch
  HS-Winfiller+_Guia.pdf         ... auf Spanisch
  HS-Winfiller+_Guide.pdf        ... auf Französisch
  README.de.txt                  diese Datei
  README.txt, README.es.txt, README.fr.txt   Englisch, Spanisch, Französisch

VORAUSSETZUNGEN
  Windows 10 oder 11, 64 Bit. Keine Installation, kein .NET, keine
  VB-Runtime nötig. EXE in einen beliebigen Ordner kopieren und starten.

KURZANLEITUNG
  1. "Tabelle öffnen" (Tab-getrennte .txt/.dat) oder "Excel-Import".
  2. "Script öffnen" (.fil) oder Script im Editor schreiben.
  3. Startzeile in der Tabelle anklicken.
  4. "Zeilenweise" (eine Zeile) oder "als Schleife" (alle Zeilen) klicken.
     Ohne Fensterbefehl (W/F/f) im Script eine "Wartezeit bei Start"
     einstellen und in dieser Zeit ins Zielprogramm wechseln.

AUFZEICHNEN
  "Aufzeichnen" schreibt Tastatureingaben im Zielprogramm als k-Zeilen
  ins Script (hinter der Cursorzeile). Vorher gilt die "Wartezeit bei
  Start". Als erste Zeile wird der Fenstertitel als Kommentar notiert,
  z.B. #F*Unbenannt – Editor. Jede Sondertaste (Tab, Enter, Pfeile, Pos1, Ende, Rück, F-Tasten
  ...) und jede Strg-/Alt-Kombination beginnt eine neue Zeile, z.B.
  kMüller{TAB}. Mausklicks und Pausen werden nicht aufgenommen.
  Ende: 3x hintereinander Strg drücken oder STOP.

NOT-AUS
  Taste PAUSE  oder  Strg+Alt+X   (wirkt auch, wenn ein anderes Programm
  im Vordergrund ist), außerdem Schaltfläche STOP bzw. Alt+S.

TASTENKÜRZEL
  Alt+Z  Zeilenweise      Alt+L  als Schleife     Alt+M  Mausposition merken
  Alt+B  Beenden          Strg+O Script öffnen    Strg+S Script speichern

SPRACHE
  Deutsch, Englisch, Spanisch, Französisch. Beim ersten Start gilt die
  Anzeigesprache von Windows (sonst Englisch). Umschalten: Schaltfläche
  mit der Weltkugel oben rechts. Für einen einzelnen Start:
  HS-Winfiller+.exe /lang:de  (oder en, es, fr)
  Aus Excel importierte Zahlen und Datumswerte folgen der
  Regionseinstellung von Windows, nicht der Programmsprache.

EINSTELLUNGEN
  Werden beim Beenden in der Registry gespeichert unter
  HKEY_CURRENT_USER\Software\HS-Winfiller+

HINWEISE
  - Läuft das Zielprogramm mit Administratorrechten, HS-Winfiller+
    ebenfalls "Als Administrator ausführen".
  - Zeigt der Explorer noch das alte Programmsymbol, die EXE umbenennen
    oder verschieben (Windows speichert Symbole zwischen).
  - Alle Scriptbefehle: Schaltfläche "Hilfe" im Programm oder Anleitung.
