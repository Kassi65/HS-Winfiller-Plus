# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Überblick

HS_WinFiller („Tastatur Makro-Abspieler“, HubeSoft) spielt Tastatur-/Mausmakros gegen andere Windows-Anwendungen ab. Die Daten kommen zeilenweise aus einer Tab-getrennten Datei, gesteuert wird über ein zeilenorientiertes Script (`.fil`).

Das Repo befindet sich in der Umstellung von VB6 auf C# / .NET 10 / WPF (Fluent-Optik über WPF-UI).

## Befehle

- Voraussetzungen: .NET 10 SDK; für die Anleitung Python mit `reportlab`; für den Screenshot PowerShell 7 (`pwsh`)
- Alles bauen und testen: `dotnet test` (im Repo-Stamm, `HsWinFiller.sln`)
- Einzelner Test: `dotnet test --filter "FullyQualifiedName~InterpreterTests.YSkipsOnlyNextLine"`
- App aus dem Quellcode starten: `dotnet run --project src/HsWinFiller.App -- tools/Beispiel.fil` (erstes Argument = Script; beim Beenden werden die Einstellungen in die Registry geschrieben)
- Portable Einzeldatei-EXE: `dotnet publish src/HsWinFiller.App -c Release -r win-x64 -o publish`
- Nach dem Publish von Hand (kein Build-Target dafür): `publish/HS-WinfillerPlus.exe` in `HS-Winfiller+.exe` umbenennen, die vier Endanwender-Texte (`README.txt` englisch, `README.de.txt`, `README.es.txt`, `README.fr.txt`) und die vier PDF-Anleitungen nach `publish/` kopieren; die Sprach-Unterordner (`de`, `es`, `fr`) entstehen bei der Einzeldatei nicht, die Texte stecken in der EXE
- Anleitungen: `python tools/make-manual.py <version> [de en es fr]` → `docs/HS-Winfiller+_Anleitung.pdf` (de), `_Manual.pdf` (en), `_Guia.pdf` (es), `_Guide.pdf` (fr). Gliederung in `make-manual.py`, Texte je Sprache in `tools/manual/<sprache>.py`, Bausteine in `tools/manual/layout.py` (reportlab, Schriften Segoe UI)
- Screenshots (nach Publish und Umbenennen): `pwsh tools/make-screenshot.ps1 -Sprache de|en|es|fr` startet `publish/HS-Winfiller+.exe` mit `/lang:` und dem Beispiel-Script der Sprache (`Beispiel`/`Example`/`Ejemplo`/`Exemple.fil`), schreibt `docs/img/hauptfenster_<sprache>.png`, nimmt nur dieses Fenster per PrintWindow auf (Startgröße 1180×900 aus `MainWindow.xaml`; nie den Bildschirm abfotografieren, andere Fenster könnten davor liegen) und beendet die App hart, damit die Registry-Einstellungen unberührt bleiben. Bei geändertem Layout die nummerierten Markierungen (`MARKEN`) in `make-manual.py` anpassen und in allen vier PDFs prüfen.
- Bei geänderten Befehlen oder geänderter Oberfläche die `README*.txt`, die `README*.md` und die Anleitungen in allen vier Sprachen nachziehen
- Sprachprüfung: `pwsh tools/Pruefe-Sprachen.ps1` (alle Schlüssel in allen Sprachen, gleiche Platzhalter, nichts Unbenutztes)
- Kein Linter konfiguriert

## Zwei Repositories

- Dieses Repo ist das **interne** (mit VB6-Original). Die **öffentliche** Version (MIT-Lizenz, `LICENSE`) wird daraus erzeugt: `pwsh tools/export-public.ps1 [-Target <Ordner>] [-Message <Commit-Text>]` kopiert den eingecheckten Stand (`git ls-files`) ohne `HS_WinFiller_VB/` und ohne das Export-Script selbst in ein eigenes Repo (Standard: `..\HS_Winfiller+_public`), prüft alle Textdateien auf verbotene Begriffe und committet dort. Nur eingecheckte Änderungen werden übernommen.
- In allen Dateien außerhalb von `HS_WinFiller_VB/` dürfen keine Hinweise auf den früheren Arbeitgeber oder fremde Marken/Produkte als Beispiele stehen (Liste der verbotenen Begriffe: `$Forbidden` in `tools/export-public.ps1`); Beispiele neutral halten („Artikelverwaltung“, „Editor“, „Rechner“). Technisch nötige Namen (Windows, Excel-Import, .NET) sind erlaubt.
- Nicht durch Tests abgedeckt (manuell gegen ein echtes Zielfenster prüfen): `HsWinFiller.Windows` und die WPF-Oberfläche

## Aufbau

- `HS_WinFiller_VB/` – VB6-Original, nur als Referenz und nur im internen Repo (`frmMain.frm` enthält die gesamte Logik, `ScriptBefehle.txt` ist die maßgebliche Befehlsreferenz). Die Dateien sind ANSI (Windows-1252); nicht als UTF-8 neu speichern.
- `src/HsWinFiller.Core` – Kern ohne Oberfläche:
  - `ScriptProgram` (Parser, Sprungmarken, `'INCLUDE`)
  - `ScriptInterpreter` (eine gemeinsame Implementierung für „Zeile“ und „Schleife“, async, abbrechbar)
  - `DataSheet` (Tab-getrennte Tabelle; Zeile 0 = Spaltennummern, Daten ab Zeile 1, Spalten ab 0)
  - `VbText` (VB6-Semantik von `Val`/`Mid`)
  - `ExcelImporter` (erstes Blatt aus .xls/.xlsx über ExcelDataReader → `DataSheet`)
  - `KeyRecorder` (macht aus aufgezeichneten Tasten `k`-Zeilen: Sondertasten und Strg-/Alt-Kombinationen beenden eine Zeile, 3× Strg beendet die Aufzeichnung; das ViewModel schreibt zuerst den Zielfenstertitel als `#F<Titel>` – `#`-Zeilen sind Kommentare; nutzt `SendKeysParser.KeyName`/`EscapeChar`, damit Aufzeichnungen 1:1 abspielbar sind)
  - `.fil`-Scripts und Datendateien werden wegen der Kompatibilität mit vorhandenen VB6-Dateien als ANSI gelesen und geschrieben (`FileEncoding.Ansi` in `DataSheet.cs`).
  - Jeder Zugriff aufs Betriebssystem läuft über die Schnittstellen in `Abstractions.cs` (`IKeyboard`, `IMouse`, `IWindowService`, `IProcessLauncher`, `IUserNotifier`, `IDelay`), damit Tests Fakes verwenden können.
- `tests/HsWinFiller.Tests` – xUnit-Tests (Fakes in `InterpreterTests.cs`)
- `src/HsWinFiller.Windows` – Win32-Implementierungen: `Win32Keyboard` (SendInput; die SendKeys-Syntax parst `Core/SendKeysParser`), `Win32Mouse` (rechnet die alten, DPI-unbewussten Scriptkoordinaten mit dem System-DPI-Faktor um), `Win32WindowService` (trifft nie die eigenen Fenster), `ProcessLauncher`, `KeyboardHook` (globaler WH_KEYBOARD_LL-Hook für die Aufzeichnung; ignoriert injizierte Eingaben und die eigenen Fenster, ToUnicodeEx mit No-State-Change-Flag, setzt Tottasten zusammen), `RegistrySettings` (HKCU\Software\HS-Winfiller+; einmalige Übernahme der letzten Dateipfade aus dem VB6-Schlüssel)
- `src/HsWinFiller.App` – WPF + WPF-UI (Fluent/Mica, hell/dunkel) + AvalonEdit; `MainViewModel` enthält die gesamte Oberflächenlogik (CommunityToolkit.Mvvm), Dialoge laufen über `IDialogs`. Die Assembly heißt `HS-WinfillerPlus` (ein `+` im Assembly-Namen macht die WPF-Pack-URIs kaputt); der überall angezeigte Produktname ist „HS-Winfiller+“. Globaler Not-Aus: Pause oder Strg+Alt+X.
- Versionierung von Hand und dreistellig: `<Version>` in `Directory.Build.props` (z. B. 4.2.0). Ein kleines Release erhöht die letzte Stelle (4.2.1, 4.2.2 …); keine Build- oder Revisionsnummern. Dabei auch die Kopfzeile der `README*.txt` anpassen, die Anleitungen mit `make-manual.py <version>` neu erzeugen; GitHub-Tag `v<Version>`.

## Ablauf eines Laufs

- `MainViewModel` hält **einen** `ScriptInterpreter` für die ganze Sitzung: interne Variablen (`Q`/`D`) und das zuletzt mit `F`/`f` gefundene Fenster (für `C`) bleiben zwischen den Läufen erhalten.
- Vor jedem Lauf wird der Editortext neu geparst; Programm, Tabelle, Zeile/Spalte und `ScriptSettings` werden neu gesetzt.
- Der Interpreter meldet sich über Events (`CommandStarting`, `PositionChanged`, `StartDelayBegins`); `MainViewModel` ist zugleich `IUserNotifier`.
- Unbekannte Befehlszeichen werden stillschweigend ignoriert.

## Sprachen (de, en, es, fr)

- Alle sichtbaren Texte stehen in `src/HsWinFiller.Core/Texte.resx` (neutral = Englisch) und `.de/.es/.fr.resx`; Zugriff im Code über `Texte.T`/`Texte.F`, in XAML über `{local:T Schlüssel}`. Keine festen Texte im Code.
- `Core/Sprache.cs` ist eine Kopie aus der HubeSoft-Designvorlage (hier mit `#nullable disable`): Startparameter `/lang:`, gespeicherte Wahl (Registry-Wert `Language`, `system` = Windows-Sprache), sonst Englisch. `/lang:` ändert die gespeicherte Wahl nicht.
- Umschalten wirkt sofort: `App/Loc.cs` meldet den Indexer als geändert, alle `{local:T}`-Bindungen aktualisieren sich. Texte, die im Code gesetzt werden (Statuszeile, Auswahllisten, Tasten-Palette), werden als Funktion gespeichert oder bei `LanguageChanged` neu aufgebaut.
- `**fett**` in einem Text wertet nur die angehängte Eigenschaft `local:Rich.Text` aus.
- `App/HelpText.cs` enthält die Befehlsübersicht viermal; Änderungen in allen Fassungen nachziehen.
- Importierte Excel-Werte folgen der Windows-Region (`ExcelImporter.Culture`, beim Start gesetzt), nicht der Programmsprache, weil sie in andere Programme getippt werden.
- Scriptbefehle und Dateiformate sind in allen Sprachen gleich.
- Tests mit festem Meldungstext setzen die Sprache selbst (`Sprache.Setzen("de")`); deshalb laufen die Tests nicht parallel (`SprachTests.cs`).

## Änderungen, die mehrere Stellen betreffen

- Neuer oder geänderter Scriptbefehl: `ScriptInterpreter` (Verhalten), `App/HelpText.cs` (Hilfefenster in der App), `App/ScriptColorizer.cs` (Befehlsbuchstabe → Farbgruppe), `tools/manual/<sprache>.py` (PDF-Anleitungen) und Tests in `InterpreterTests.cs`
- Neue Einstellung: `ScriptSettings` (falls der Interpreter sie braucht), `AppSettings`/`RegistrySettings`, `MainViewModel` (Konstruktor, `CurrentSettings`, `RunAsync`) und `MainWindow.xaml`

## Beabsichtigte Abweichungen vom VB6-Original

- `J` wiederholt genau n-mal (VB6: n+1), und die Tastenfolge beginnt nach der zweistelligen Spalte (VB6 begann ein Zeichen zu früh). Ebenso übernimmt `Q` den Wert erst nach der zweistelligen Variablennummer.
- Der Autostart `-min` ist entfallen.
- `S` maskiert jedes `+`, nicht nur das erste; `<>` wird in Bedingungen als „ungleich“ akzeptiert (wie dokumentiert).
- `f` aktiviert den gefundenen vollständigen Titel (VB6 suchte erneut mit dem Teiltext).
- Ein relativer `'INCLUDE`-Pfad gilt ab dem Ordner des Scripts (`ScriptProgram.ResolveInclude`); liegt die Datei dort nicht, wird ab dem aktuellen Verzeichnis gesucht.
- Fenster bei `W`/`w`/`F`/`f` nicht gefunden: Das Script stoppt immer; ein Meldefenster erscheint nur mit „Fehler melden“ (VB6: `W` lief stillschweigend weiter, `f` meldete immer). Der Grund steht in `ScriptInterpreter.StopReason` und wird in Status und Protokoll angezeigt.
- Meldungen während eines Laufs werden in `MainViewModel` gesammelt und erst nach Laufende angezeigt (ein modales Fenster würde sich sonst hinter der Zielanwendung öffnen und den Lauf blockieren). `Dialogs` setzt das Hauptfenster als Besitzer der Meldefenster und holt es kurz nach vorn.
- `DataSheet.Save` schreibt keinen abschließenden Tabulator (VB6 tat das, wodurch bei jedem Speichern und Laden eine Spalte dazukam).
- Ohne geladene Datentabelle führen „Zeilenweise“/„als Schleife“ das Script einmal mit leeren Zellen aus (wie VB6); das Oberflächenlayout entspricht dem VB6-Formular (Tasten-Codes, Präfix-Hinweise, Wartezeit bei k/F, Versuche bei F, Schaltfläche M = Alt+M).
- Bewusst beibehalten: Eine nicht erfüllte `x/X/q`-Bedingung beendet das Script für diese Datenzeile; `y/Y` überspringt nur die nächste Scriptzeile; die aktuelle Zeile rückt nach jedem Scriptlauf um 1 weiter (nach `Z4` geht es also in Zeile 5 weiter); `H` stoppt, ohne weiterzurücken.
