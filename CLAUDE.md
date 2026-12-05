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
- Nach dem Publish von Hand (kein Build-Target dafür): `publish/HS-WinfillerPlus.exe` in `HS-Winfiller+.exe` umbenennen, `README.txt` (Anleitung für Endanwender) und die PDF-Anleitung nach `publish/` kopieren
- Anleitung: `python tools/make-manual.py <version>` → `docs/HS-Winfiller+_Anleitung.pdf` (reportlab, Schriften Segoe UI; Screenshot in `docs/img/`)
- Screenshot (nach Publish und Umbenennen): `pwsh tools/make-screenshot.ps1` startet `publish/HS-Winfiller+.exe` mit `tools/Beispiel.fil`, nimmt nur dieses Fenster per PrintWindow auf (Startgröße 1180×900 aus `MainWindow.xaml`; nie den Bildschirm abfotografieren, andere Fenster könnten davor liegen) und beendet die App hart, damit die Registry-Einstellungen unberührt bleiben. Bei geändertem Layout die nummerierten Markierungen in `make-manual.py` anpassen.
- Bei geänderten Befehlen oder geänderter Oberfläche `README.txt` und die Anleitung nachziehen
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
- Die Versionierung ist automatisch: `Directory.Build.props` setzt bei jedem Build `4.0.<(Jahr-2026)*366 + Tag im Jahr>.<Minute des Tages>` (Major/Minor dort ändern).

## Ablauf eines Laufs

- `MainViewModel` hält **einen** `ScriptInterpreter` für die ganze Sitzung: interne Variablen (`Q`/`D`) und das zuletzt mit `F`/`f` gefundene Fenster (für `C`) bleiben zwischen den Läufen erhalten.
- Vor jedem Lauf wird der Editortext neu geparst; Programm, Tabelle, Zeile/Spalte und `ScriptSettings` werden neu gesetzt.
- Der Interpreter meldet sich über Events (`CommandStarting`, `PositionChanged`, `StartDelayBegins`); `MainViewModel` ist zugleich `IUserNotifier`.
- Unbekannte Befehlszeichen werden stillschweigend ignoriert.

## Änderungen, die mehrere Stellen betreffen

- Neuer oder geänderter Scriptbefehl: `ScriptInterpreter` (Verhalten), `App/HelpText.cs` (Hilfefenster in der App), `App/ScriptColorizer.cs` (Befehlsbuchstabe → Farbgruppe), `tools/make-manual.py` (PDF-Anleitung) und Tests in `InterpreterTests.cs`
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
