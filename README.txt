HS-Winfiller+  –  Keyboard macro player
Version 4.1                                   © HubeSoft 2000-2026
====================================================================
Deutsch: README.de.txt   Español: README.es.txt   Français: README.fr.txt

WHAT IS IT?
HS-Winfiller+ automatically enters data from a tab-separated table (or
an Excel file) into the input forms of other Windows programs. It is
controlled by a command script (*.fil) that is processed once for every
table row.
Successor of HS_WinFiller 1.x – existing .fil scripts and data files
keep working unchanged.

FILES
  HS-Winfiller+.exe              the program (portable, a single file)
  HS-Winfiller+_Manual.pdf       detailed manual with all commands
  HS-Winfiller+_Anleitung.pdf    the same manual in German
  HS-Winfiller+_Guia.pdf         ... in Spanish
  HS-Winfiller+_Guide.pdf        ... in French
  README.txt                     this file
  README.de.txt, README.es.txt, README.fr.txt   German, Spanish, French

REQUIREMENTS
  Windows 10 or 11, 64-bit. No installation, no .NET and no VB runtime
  needed. Copy the EXE into any folder and start it.

QUICK GUIDE
  1. "Open table" (tab-separated .txt/.dat) or "Excel import".
  2. "Open script" (.fil) or write a script in the editor.
  3. Click the first row in the table.
  4. Click "Single row" (one row) or "As loop" (all rows).
     If the script has no window command (W/F/f), set a "Delay at
     start" and switch to the target program during this time.

RECORDING
  "Record" writes your typing in the target program into the script as
  k lines (after the cursor line). "Delay at start" applies first. The
  first line notes the window title as a comment, e.g.
  #F*Untitled – Editor. Every special key (Tab, Enter, arrows, Home,
  End, Backspace, F keys ...) and every Ctrl/Alt combination starts a
  new line, e.g. kSmith{TAB}. Mouse clicks and pauses are not recorded.
  To end: press Ctrl 3 times in a row, or STOP.

EMERGENCY STOP
  PAUSE key  or  Ctrl+Alt+X   (also works while another program is in
  front), plus the STOP button or Alt+S.

KEYBOARD SHORTCUTS
  Alt+Z  Single row       Alt+L  As loop           Alt+M  Remember mouse position
  Alt+B  Exit             Ctrl+O Open script       Ctrl+S Save script

LANGUAGE
  English, German, Spanish, French. On the first start the Windows
  display language is used (otherwise English). Switch with the globe
  button at the top right. For a single start:
  HS-Winfiller+.exe /lang:en  (or de, es, fr)
  Numbers and dates imported from Excel follow the Windows region
  setting, not the program language.

SETTINGS
  Saved on exit in the registry under
  HKEY_CURRENT_USER\Software\HS-Winfiller+

NOTES
  - If the target program runs with administrator rights, start
    HS-Winfiller+ with "Run as administrator" as well.
  - If Explorer still shows the old program icon, rename or move the
    EXE (Windows caches icons).
  - All script commands: "Help" button in the program, or the manual.
