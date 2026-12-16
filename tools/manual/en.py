"""Texte der Anleitung: Englisch."""

T = {
    "datei": "HS-Winfiller+_Manual.pdf",
    "titel": "User manual",
    "untertitel": "Keyboard macro player",
    "seite": "Page",
    "inhalt": "Contents",
    "tipp": "Tip",
    "hinweis": "Note",
    "kapitel": [
        "What is HS-Winfiller+?", "Starting and settings", "The main window", "Quick start: running a script",
        "The data table", "The command script", "Command reference", "Key codes", "Mouse commands",
        "Parameters (delays)", "Cancelling, keyboard shortcuts, log", "Examples",
        "Tips and troubleshooting", "Differences from version 1.x",
    ],

    # 1
    "was_1": "HS-Winfiller+ automatically transfers data from a table into the input forms of other Windows "
             "programs, for example an article or customer management system. It types the values as if someone "
             "were sitting at the keyboard: field content, Tab, next field content, Enter …",
    "was_2": "Two files control the process:",
    "was_dateien": [
        "<b>Data table</b> – a tab-separated text file (<font name='Mono'>.txt</font> or "
        "<font name='Mono'>.dat</font>), e.g. saved from Excel as “Text (Tab delimited)”, or an Excel file imported "
        "directly. Each row is one record.",
        "<b>Command script</b> (<font name='Mono'>.fil</font>) – defines line by line what is entered: which "
        "column, which keys, which window to wait for, and so on.",
    ],
    "was_3": "The script is processed from top to bottom <b>once for every table row</b> – either for a single row "
             "(“Single row”) or automatically for all following rows (“As loop”).",
    "was_kasten": "HS-Winfiller+ is the successor of the VB6 program <b>HS_WinFiller 1.x</b>. Existing "
                  "<font name='Mono'>.fil</font> scripts and data files can be used without changes.",

    # 2
    "start": [
        "The program consists of a single file, <font name='Mono'>HS-Winfiller+.exe</font>. No installation is "
        "required; copy the file into any folder and start it with a double-click.",
        "Requirement: Windows 10 or 11 (64-bit). No other software (.NET, VB runtime, OCX) is needed.",
        "<b>Language:</b> English, German, Spanish and French. On the first start the Windows display language is "
        "used (English for any other language). Switch with the <b>globe</b> button at the top right; the window "
        "changes immediately. “Same as Windows” follows the Windows language again.",
        "On start, the script and data table used last are loaded automatically.",
        "A script can optionally be passed on the command line: "
        "<font name='Mono'>HS-Winfiller+.exe \"C:\\Scripts\\Example.fil\"</font>. With "
        "<font name='Mono'>/lang:en</font>, <font name='Mono'>de</font>, <font name='Mono'>es</font> or "
        "<font name='Mono'>fr</font> you set the language for this one start.",
        "All settings (delays, recently used files, language, appearance, “always on top”) are saved on exit in the "
        "registry under <font name='Mono'>HKEY_CURRENT_USER\\Software\\HS-Winfiller+</font>.",
        "On the very first start HS-Winfiller+ takes over the recently used files of the old program "
        "HS_WinFiller 1.x, if there are any.",
    ],

    # 3
    "kopf_bereiche": ["No.", "Area", "Function"],
    "bereiche": [
        ("Toolbar", "Open/save script, open/save data table, Excel import. On the right: language (globe), "
                    "appearance (System, Light, Dark) and Help with the complete command list."),
        ("Mouse position", "The <b>M</b> button (Alt+M) remembers the current mouse position for mouse commands; "
                           "“current” shows the position continuously (see chapter 9)."),
        ("Data table", "The loaded data. The column headers are the column numbers (starting at 0), on the left are "
                       "the row numbers (starting at 1). The selected row is the current row."),
        ("Key codes", "A click inserts the code into the script at the cursor, e.g. "
                      "<font name='Mono'>{TAB}</font>. Orange: the modifier keys Shift, Ctrl, Alt."),
        ("Prefix hints", "A short overview of the most important commands."),
        ("Parameters", "Delay at start, Delay after k, Delay for F, Attempts for F, Report errors "
                       "(see chapter 10)."),
        ("Command script", "Editor with line numbers; commands are highlighted in colour. While running, the "
                           "current script line has a yellow background."),
        ("Log", "Every executed command with its time, plus messages. Can be cleared and saved."),
        ("Run", "<b>Single row</b> (Alt+Z), <b>As loop</b> (Alt+L), <b>STOP</b> (Alt+S), <b>Record</b> "
                "(chapter 6), “always on top”."),
        ("Status", "Current row/column and number of table rows; “Go to row” sets the current row. Far right: "
                   "Exit (Alt+B)."),
    ],

    # 4
    "schnell": [
        "<b>Load the data table:</b> “Open table” (tab-separated text file) or “Excel import”. If the script "
        "contains a line <font name='Mono'>'INCLUDE &lt;file&gt;</font>, the table is loaded along with it.",
        "<b>Load or write a script:</b> “Open script”, or type directly in the editor. Keep it with “Save” "
        "(Ctrl+S).",
        "<b>Choose the first row:</b> click the row in the table or use “Go to row” at the bottom.",
        "<b>Prepare the target program:</b> open the input form in the target program.",
        "<b>Start:</b> “Single row” for exactly one table row, or “As loop” for all rows from the current one.",
        "If the script has no window command (<font name='Mono'>W</font>, <font name='Mono'>F</font>, "
        "<font name='Mono'>f</font>), the keys go to whichever window is in front. In that case set a "
        "<b>Delay at start</b> (e.g. 5 s) and click into the target program during this time.",
        "<b>Watch and cancel if necessary:</b> the current script line is marked in yellow; the <b>Pause</b> key "
        "or <b>Ctrl+Alt+X</b> stops immediately – even while the target program is in front.",
    ],
    "schnell_tipp": "After each pass through the script the current row moves on by one table row. So you can click "
                    "“Single row” repeatedly to proceed row by row.",
    "schnell_ohne": "If <b>no</b> data table is loaded, the script still runs once (column commands then return "
                    "empty values). This way you can also play plain key sequences.",

    # 5
    "daten": [
        "<b>Format:</b> text file, columns separated by tabs, Windows (ANSI) character set. The number of columns "
        "comes from the first non-empty line. Empty lines are skipped when loading.",
        "<b>Excel import:</b> reads the first worksheet of an <font name='Mono'>.xlsx</font> or "
        "<font name='Mono'>.xls</font> file. You are then offered to save the table as a text file next to the "
        "Excel file. Excel itself does not have to be installed.",
        "Numbers, dates and true/false values from Excel are written according to the <b>Windows region "
        "setting</b> – independent of the program language.",
        "<b>Columns</b> are counted from <b>0</b> (first column = 0), <b>rows</b> from <b>1</b>.",
        "<b>Editing:</b> double-click (or F2) a cell, change the value, press Enter. Changed tables are marked "
        "with *; on exit you are asked whether to save.",
        "<b>Current row:</b> click a row or use “Go to row”. Clicking a cell also sets the current column.",
    ],

    # 6
    "script_1": "Every line of the script is a command. The <b>first character</b> determines the command, the "
                "rest of the line is its value. <b>Upper and lower case differ</b> – "
                "<font name='Mono'>K</font> and <font name='Mono'>k</font> are different commands.",
    "code_einstieg": [
        "'comment: this line is not executed",
        "fArticle           wait for a window whose title contains 'Article'",
        "S0                 type the contents of column 0",
        "K{TAB}             press Tab",
        "S1                 type the contents of column 1",
        "K{ENTER}           press Enter",
    ],
    "rechts_erklaerung": "(The notes on the right are only explanations and do not belong in the script.)",
    "script_regeln": [
        "Empty lines and unknown commands are skipped.",
        "<font name='Mono'>'INCLUDE C:\\path\\data.txt</font> defines which data table belongs to the script; it "
        "is loaded when the script is opened. A relative path (e.g. <font name='Mono'>'INCLUDE data.txt</font> "
        "or <font name='Mono'>'INCLUDE ..\\Data\\data.txt</font>) starts at the folder containing the script.",
        "For column numbers, variable numbers etc.: where “2 digits” is stated, always write two digits, e.g. "
        "<font name='Mono'>A03</font> for column 3.",
        "The command letters are the same in every language; a script runs regardless of the program language.",
    ],
    "aufz_titel": "Creating a script by recording",
    "aufz_1": "Instead of entering the keys by hand, you can record your typing in the target program. It appears "
              "live as <font name='Mono'>k</font> lines in the command script.",
    "aufz_schritte": [
        "Put the cursor in the script line <b>after</b> which the recording is to be inserted (if it is in an empty "
        "line, recording starts there).",
        "Click <b>Record</b>. Switch to the target program during the “Delay at start”. A blinking red "
        "“Recording” appears below the command hints.",
        "Type in the target program as usual. Every special key (Tab, Enter, arrows, Home, End, Backspace, Del, "
        "Esc, F keys …) and every Ctrl/Alt combination ends the script line.",
        "<b>To end:</b> press <b>Ctrl</b> three times in a row (or STOP). These Ctrl presses are not recorded.",
    ],
    "code_aufzeichnung": ["#F*Untitled – Editor", "kSmith{TAB}", "kMain Street 1{+}2{ENTER}", "k{DOWN}", "k^s"],
    "aufz_2": "The first line names the window in which you recorded. Lines starting with "
              "<font name='Mono'>#</font> are comments; delete the <font name='Mono'>#</font> and it becomes an "
              "<font name='Mono'>F</font> command that waits for this window during playback.",
    "aufz_kasten": "Mouse clicks and pauses are <b>not</b> recorded. During playback “Delay after k” applies after "
                   "every line. Afterwards you can replace fixed values in the script with column commands (e.g. "
                   "<font name='Mono'>S0</font>) and add window commands.",

    # 7
    "kopf_befehl": ["Command", "Effect", "Example"],
    "bef_tastatur": "Keyboard and table values",
    "tab_tastatur": [
        ["K", "Send keys (key codes: see chapter 8).", "KHello world<br/>K{TAB}{TAB}"],
        ["k", "Like K, followed by the pause “Delay after k”.", "k{DOWN}"],
        ["S", "Send the contents of a column of the current row. A “+” in the contents is sent as a character.", "S2"],
        ["s", "Like S, but without special treatment of “+” (the contents are read as key codes).", "s2"],
        ["A", "Send a column; if it is empty, the fallback text instead.<br/>A[column, 2 digits][fallback text]",
         "A02is empty"],
        ["V", "Send the value of a fixed cell: V[row][column], 2 digits each. The current row stays.", "V0502"],
        ["J", "Send keys as often as the number in the column says; “Delay after k” after each repetition."
              "<br/>J[column, 2 digits][keys]", "J01{F7}"],
        ["Q", "Set an internal variable (00–99) to a text.<br/>Q[no., 2 digits][text]", "Q03Hello"],
        ["D", "Send an internal variable as typed input.", "D03"],
    ],
    "bef_bedingungen": "Conditions",
    "bedingungen_1": "Structure: <font name='Mono'>command + column (2 digits) + relation + value</font>. "
                     "Relations: <font name='Mono'>&gt;</font> greater, <font name='Mono'>&lt;</font> less, "
                     "<font name='Mono'>=</font> equal, <font name='Mono'>!</font> or "
                     "<font name='Mono'>&lt;&gt;</font> not equal.",
    "tab_bedingungen": [
        ["x", "Text comparison. If not met, <b>the rest of the script is skipped for this table row</b> and "
              "processing continues with the next row.", "x02&gt;\"\"<br/>x03=CHEM"],
        ["X", "Like x, but compares numbers.", "X02&gt;0.3"],
        ["q", "Comparison with an internal variable: q[column][relation][variable no.].", "q02=01"],
        ["y", "Text comparison. If not met, <b>only the next script line</b> is skipped.", "y03!DIM"],
        ["Y", "Like y, but compares numbers.", "Y04&gt;10"],
    ],
    "bef_fenster": "Windows, programs, pauses",
    "tab_fenster": [
        ["W / w", "Focus the window whose title contains the text (without waiting). If there is no such window, "
                  "the script stops.", "WCalculator"],
        ["F", "Wait until a window with <b>exactly</b> this title appears and activate it (parameters “Delay/"
              "Attempts for F”).", "FCalculator"],
        ["f", "Wait until a window whose title <b>contains</b> the text appears and activate it.", "falculat"],
        ["C / c", "Wait until the window last found with F/f has been closed.", "C"],
        ["R", "Start a program.", "Rcalc.exe"],
        ["P / p", "Pause in seconds.", "P0.5"],
    ],
    "bef_ablauf": "Flow control",
    "tab_ablauf": [
        [":", "Jump label.", ":Target1"],
        ["G", "Go to a jump label.", "GTarget1"],
        ["Z", "Set the current table row (Z4) or move ahead (Z+2). After the pass it moves on by one row as usual.",
         "Z4<br/>Z+2"],
        ["N", "Cancel with a message as soon as the current table row is greater than N.", "N32"],
        ["H / h", "Breakpoint: execution stops here; the current row stays.", "H"],
        ["'", "Comment. Special case <font name='Mono'>'INCLUDE &lt;file&gt;</font> (see chapter 6).", "'Test"],
    ],
    "bef_maus_verweis": "Mouse commands M and m: see chapter 9.",

    # 8
    "tasten_1": "In K, k, J and A commands, special keys are written in curly braces. The notation is the same as "
                "in the previous program.",
    "kopf_code": ["Code", "Key", "Code", "Key"],
    "tab_codes": [
        ["{ENTER} or ~", "Enter", "{TAB}", "Tab"],
        ["{ESC}", "Escape", "{BS}", "Backspace"],
        ["{DEL}", "Delete", "{INSERT} / {INS}", "Insert"],
        ["{HOME}", "Home", "{END}", "End"],
        ["{PGUP}", "Page up", "{PGDN}", "Page down"],
        ["{LEFT} {RIGHT}", "Left/right arrow", "{UP} {DOWN}", "Up/down arrow"],
        ["{F1} … {F16}", "Function keys", "{LEFT 3}", "Press the key 3×"],
    ],
    "kopf_zeichen": ["Character", "Meaning", "Example"],
    "tab_zeichen": [
        ["+", "Shift for the next key", "+a → A,  +{TAB} → Shift+Tab"],
        ["^", "Ctrl for the next key", "^c → Ctrl+C,  ^{F3}"],
        ["%", "Alt for the next key", "%{F4} → Alt+F4"],
        ["( )", "Group: the modifier applies to several keys", "+(abc) → ABC"],
        ["{+} {^} {%} {~}", "send the character itself", "3{+}4 → 3+4"],
        ["{(} {)} {{} {}}", "send brackets and braces as characters", "{{}x{}} → {x}"],
    ],
    "tasten_kasten": "Accented and special characters (é, ñ, ü, ß, €, @ …) are typed directly. Characters that do "
                     "not exist on the keyboard layout are sent as Unicode characters.",

    # 9
    "tab_maus": [
        ["M", "Mouse click at screen position x/y (4 digits each).", "M0012/0123"],
        ["m", "Double-click at the position.", "m0640/0480"],
    ],
    "maus_titel": "<b>Finding a position:</b>",
    "maus_schritte": [
        "HS-Winfiller+ must be the active window (e.g. place it next to the target program with “always on top”).",
        "Move the mouse pointer to the target spot in the other program.",
        "Press <b>Alt+M</b> (or the <b>M</b> button). The position appears in large print in the mouse area and in "
        "the log.",
        "“Insert M command” adds a new script line <font name='Mono'>Mxxxx/yyyy</font>. A double-click on the "
        "position inserts only <font name='Mono'>xxxx/yyyy</font> at the cursor (e.g. after an "
        "<font name='Mono'>m</font> you typed yourself).",
    ],
    "maus_kasten": "The coordinates are compatible with scripts from HS_WinFiller 1.x – also with Windows scaling "
                   "above 100 %. However, mouse commands always depend on screen resolution and window position; "
                   "keyboard commands are usually more reliable.",

    # 10
    "kopf_parameter": ["Parameter", "Meaning", "Default"],
    "tab_parameter": [
        ["Delay at start", "Pause in seconds before the first command, once per click on “Single row” or “As loop” "
                           "(also before recording). Time to switch to the target program. STOP cancels it.", "0"],
        ["Delay after k", "Pause in seconds after every k command and every J repetition.", "0.3"],
        ["Delay for F", "Extra pause if the window of an F command is still missing after the set number of "
                        "attempts (and after twice that); a beep sounds.", "0.5"],
        ["Attempts for F", "Number of search attempts (about 20 ms each) until the first extra pause. Cancelled "
                           "after three times this number.", "50"],
        ["Report errors", "If W, F or f do not find the window, the script always stops (also in a loop). When "
                          "checked, a message is shown as well; otherwise the reason appears only in the status and "
                          "the log.", "off"],
    ],
    "parameter_1": "Numbers can be entered with a point or a comma (0.3 or 0,3). The values apply from the next "
                   "start of a run.",

    # 11
    "kopf_tasten": ["Key", "Function"],
    "tab_kuerzel": [
        ["Pause  or  Ctrl+Alt+X", "<b>Emergency stop</b> – stops immediately, even while another program is in front."],
        ["Alt+S / STOP button", "Stop (while HS-Winfiller+ is active)."],
        ["Alt+Z", "Run a single row"],
        ["Alt+L", "Run as loop"],
        ["Alt+M", "Remember the mouse position"],
        ["Alt+B", "Exit"],
        ["Ctrl+O / Ctrl+S", "Open / save script"],
    ],
    "abbruch_1": "After a stop the current row moves on by one table row, as before. At a breakpoint (H) it stays. "
                 "The <b>log</b> shows every command with its time and messages such as “Window not found”; “Save” "
                 "stores it as a text file.",

    # 12
    "bsp1_titel": "Transferring records into an input form",
    "code_bsp1": [
        "'INCLUDE C:\\Data\\articles.txt",
        "fArticle management",
        "K{ESC}",
        "K^n",
        "fNew article",
        "P0.3",
        "S0",
        "K{TAB}{TAB}",
        "S1",
        "K{TAB}",
        "A02---",
        "K^s",
    ],
    "bsp1_text": "Waits for the article management window, creates a new record with Ctrl+N, waits for the “New "
                 "article …” form, enters columns 0, 1 and 2 (column 2 replaced by “---” if empty) and saves with "
                 "Ctrl+S.",
    "bsp2_titel": "Skipping rows and branching",
    "code_bsp2": [
        "x05=kg           only process rows with the unit 'kg'",
        "S0",
        "K{TAB}",
        "Y03>10           next line only if column 3 > 10",
        "K{F8}",
        "GEnd",
        "KNever executed",
        ":End",
        "K{ENTER}",
    ],
    "bsp2_text": "(The notes on the right do not belong in the script.)",
    "bsp3_titel": "Plain key sequence without a data table",
    "code_bsp3": ["P5", "k2.1{ENTER}", "k{DOWN}", "k{DOWN}", "k2{ENTER}"],
    "bsp3_text": "Without a loaded table the script runs once. With “Delay at start” instead of "
                 "<font name='Mono'>P5</font> you can set the first pause without changing the script.",

    # 13
    "kopf_problem": ["Problem", "Cause / remedy"],
    "tab_probleme": [
        ["No keys arrive in the target program.",
         "The target program was not in front: put a window command (f/F/W) at the beginning, or use “Delay at "
         "start” and click into the target program in time."],
        ["Message “The keys could not be sent”.",
         "The target program runs with administrator rights. Start HS-Winfiller+ with “Run as administrator” "
         "as well."],
        ["Input ends up in the wrong fields or gets lost.",
         "The target program is too slow: use k instead of K and increase “Delay after k”, or add P pauses, "
         "especially after Enter and when forms change."],
        ["“Window not found”.",
         "Check the window title: F needs the exact title, f only part of it. Increase “Attempts for F” if the "
         "window opens slowly."],
        ["“Label … not found”.", "Each G needs a line :Name with exactly the same spelling."],
        ["“The last row of the table has been processed”.",
         "The current row is beyond the end of the table: set it again with “Go to row” or by clicking in the table."],
        ["The mouse click misses.",
         "Determine the position again with Alt+M; window position and screen resolution must be the same as when "
         "you recorded it."],
    ],

    # 14
    "alt_1": "Existing scripts keep working. The following errors of the old program have been fixed:",
    "alt_fehler": [
        "<font name='Mono'>J</font> now repeats <b>exactly n times</b> (previously n+1 times), and the keys start "
        "correctly after the two-digit column number.",
        "<font name='Mono'>Q</font> stores the text correctly after the two-digit variable number.",
        "<font name='Mono'>S</font> sends <b>every</b> “+” of a cell as a character (previously only the first).",
        "In conditions, <font name='Mono'>&lt;&gt;</font> is recognised as “not equal”, as documented.",
        "<font name='Mono'>f</font> reliably activates the window it found.",
        "“Delay for F” is actually used.",
        "Saving the data table no longer adds an empty column.",
    ],
    "alt_2": "The start parameter <font name='Mono'>-min</font> has been dropped. New features include: keyboard "
             "recording, emergency stop by keyboard, log, highlighting of the current script line, Excel import for "
             "<font name='Mono'>.xlsx</font>, “Delay at start”, light/dark appearance, a user interface in four "
             "languages, more function keys in the key codes and support for high screen resolutions.",
}
