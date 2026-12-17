# HS-Winfiller+

[English](README.md) · **Deutsch** · [Español](README.es.md) · [Français](README.fr.md)

**Tastatur-Makro-Abspieler für Windows.** HS-Winfiller+ trägt Daten aus einer Tabelle automatisch in die Eingabemasken anderer Windows-Programme ein. Es tippt die Werte so ein, als säße jemand an der Tastatur. Gesteuert wird das über ein einfaches Befehlsscript (`.fil`), das für jede Tabellenzeile einmal abgearbeitet wird.

![Hauptfenster](docs/img/hauptfenster_de.png)

## Funktionen

- Datentabelle als Tab-getrennte Textdatei oder Excel-Import (`.xlsx`/`.xls`, Excel muss nicht installiert sein)
- Zeilenorientierte Scriptsprache: Tasten und Sondertasten senden, Spalteninhalte eintippen, auf Fenster warten, Mausklicks, Bedingungen, Sprünge, Variablen
- Aufzeichnung von Tastatureingaben als Script
- Editor mit Syntaxhervorhebung, Anzeige der laufenden Zeile und Protokoll
- Oberfläche in Deutsch, Englisch, Spanisch und Französisch: folgt beim ersten Start der Windows-Sprache, jederzeit umschaltbar (Schaltfläche mit der Weltkugel)
- Not-Aus jederzeit mit der Taste **Pause** oder **Strg+Alt+X**
- Portabel: eine einzige EXE, keine Installation
- Nachfolger von HS_WinFiller 1.x (VB6); vorhandene Scripts und Datendateien laufen weiter

## Beispiel

```
'INCLUDE Beispiel.txt
fArtikelverwaltung
S0
K{TAB}
S1
K{ENTER}
```

Wartet auf ein Fenster, dessen Titel „Artikelverwaltung“ enthält, tippt Spalte 0 ein, drückt Tab, tippt Spalte 1 ein und drückt Enter. Das passiert für jede Zeile der Tabelle.

Alle Befehle stehen in der [Anleitung (PDF)](docs/HS-Winfiller+_Anleitung.pdf) und im Programm unter „Hilfe“. Die Anleitung gibt es auch auf [Englisch](docs/HS-Winfiller+_Manual.pdf), [Spanisch](docs/HS-Winfiller+_Guia.pdf) und [Französisch](docs/HS-Winfiller+_Guide.pdf).

## Bauen

Voraussetzung: Windows 10/11 und das [.NET 10 SDK](https://dotnet.microsoft.com/download).

```
dotnet test                                                        # bauen und Tests ausführen
dotnet run --project src/HsWinFiller.App -- tools/Beispiel.fil     # aus dem Quellcode starten
dotnet publish src/HsWinFiller.App -c Release -r win-x64 -o publish   # portable EXE
```

Die veröffentlichte Datei `publish/HS-WinfillerPlus.exe` wird für die Weitergabe in `HS-Winfiller+.exe` umbenannt.

## Aufbau

| Projekt | Inhalt |
|---|---|
| `src/HsWinFiller.Core` | Script-Parser und -Interpreter, Datentabelle, Excel-Import, Aufzeichnung, übersetzte Texte; ohne Oberfläche und ohne Win32-Zugriffe |
| `src/HsWinFiller.Windows` | Tastatur, Maus, Fenster, Tastatur-Hook und Einstellungen über Win32 |
| `src/HsWinFiller.App` | WPF-Oberfläche (WPF-UI, AvalonEdit, CommunityToolkit.Mvvm) |
| `tests/HsWinFiller.Tests` | xUnit-Tests für den Kern |
| `tools/` | Beispiel-Script, Erzeugung von Anleitung, Screenshot und Icon |

## Code signing policy

Free code signing provided by [SignPath.io](https://about.signpath.io), certificate by [SignPath Foundation](https://signpath.org).

- Committers and reviewers: [Kassi65](https://github.com/Kassi65)
- Approvers: [Kassi65](https://github.com/Kassi65)

Das Programm wird von GitHub Actions aus diesem Repository gebaut ([release.yml](.github/workflows/release.yml)) und über SignPath signiert; jede Signierung wird von Hand freigegeben.

Datenschutz: Das Programm überträgt keine Daten an andere Systeme im Netzwerk, außer der Benutzer oder die Person, die es installiert oder bedient, verlangt das ausdrücklich. (Original: „This program will not transfer any information to other networked systems unless specifically requested by the user or the person installing or operating it.“)

## Lizenz

[MIT](LICENSE) © 2000–2026 HubeSoft

Programmseite: [hubesoft.de/projekte/hs-winfiller-plus](https://hubesoft.de/projekte/hs-winfiller-plus/)
