using System.Collections.ObjectModel;
using System.Data;
using System.IO;
using System.Reflection;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;
using HsWinFiller.Core;
using HsWinFiller.Windows;
using HubeSoft.Design;
using static HsWinFiller.Core.Texte;

namespace HsWinFiller.App;

public sealed partial class MainViewModel : ObservableObject, IUserNotifier
{
    private const string AppName = "HS-Winfiller+";
    private const int MaxLogEntries = 2000;

    private readonly IDialogs _dialogs;
    private readonly ScriptInterpreter _interpreter;
    private CancellationTokenSource? _cts;
    private bool _loadingScript;

    public MainViewModel(IDialogs dialogs)
    {
        _dialogs = dialogs;
        var s = RegistrySettings.Load();
        _startDelaySeconds = s.StartDelaySeconds;
        _keyDelaySeconds = s.KeyDelaySeconds;
        _windowWaitSeconds = s.WindowWaitSeconds;
        _windowRetries = s.WindowRetries;
        _reportWindowNotFound = s.ReportWindowNotFound;
        _alwaysOnTop = s.AlwaysOnTop;
        _themeIndex = Array.IndexOf(ThemeNames, s.Theme) is var i and >= 0 ? i : 0;
        _lastScript = s.LastScript;
        _lastData = s.LastData;
        _language = s.Language;
        _languageIndex = Math.Max(Array.IndexOf(LanguageCodes, Sprache.Wahl), 0);
        ThemeChoices = [new(() => T("Design_System")), new(() => T("Design_Hell")), new(() => T("Design_Dunkel"))];
        LanguageChoices = [new(() => T("Sprache_System")), .. Sprache.Alle.Select(p => new Choice(() => p.Value.Replace("&", "")))];

        _interpreter = new ScriptInterpreter(
            _sheet, new ScriptProgram(""), new Win32Keyboard(), new Win32Mouse(), new Win32WindowService(),
            new ProcessLauncher(), this, new TaskDelay());
        _interpreter.CommandStarting += OnCommandStarting;
        _interpreter.PositionChanged += (r, c) => { Row = r; Col = c; };
        _interpreter.StartDelayBegins += seconds =>
        {
            SetStatus(() => F("Log_WarteStart", seconds));
            AddLog(CurrentCommand);
        };
        RebuildTable();
    }

    public static string[] ThemeNames { get; } = ["System", "Light", "Dark"];
    private static readonly string[] LanguageCodes = [Sprache.System, .. Sprache.Alle.Select(p => p.Key)];

    public IReadOnlyList<Choice> ThemeChoices { get; }
    public IReadOnlyList<Choice> LanguageChoices { get; }
    private string _language;              // gespeicherte Wahl; /lang ändert sie nicht
    private Func<string>? _status;         // Statustext als Funktion, damit er der Sprache folgt
    /// <summary>Nach einem Sprachwechsel (die Ansicht baut die Tasten-Palette neu auf).</summary>
    public event Action? LanguageChanged;

    [ObservableProperty] private int _languageIndex;

    public string FooterText => VersionText + "   |   " + T("Fuss_NotAus");

    partial void OnLanguageIndexChanged(int value)
    {
        if (value < 0 || value >= LanguageCodes.Length) return;
        _language = LanguageCodes[value];
        Sprache.Setzen(_language);
        Loc.Instance.Refresh();
        foreach (var c in ThemeChoices.Concat(LanguageChoices)) c.Refresh();
        OnPropertyChanged(nameof(PositionText));
        OnPropertyChanged(nameof(FooterText));
        if (_status != null) CurrentCommand = _status();
        LanguageChanged?.Invoke();
    }

    private void SetStatus(Func<string> status)
    {
        CurrentCommand = status();
        _status = status;
    }

    public static string VersionText { get; } =
        $"{AppName}  v{Assembly.GetExecutingAssembly().GetName().Version!.ToString(3)}  ©  HubeSoft";

    public ObservableCollection<string> Log { get; } = [];

    // ---- Zustand --------------------------------------------------------------------------

    private DataSheet _sheet = DataSheet.Empty();
    private string _lastScript, _lastData;

    [ObservableProperty] private string _scriptText = "";
    [ObservableProperty] private string _scriptPath = "";
    [ObservableProperty] private string _dataPath = "";
    [ObservableProperty] private bool _scriptDirty;
    [ObservableProperty] private bool _dataDirty;
    [ObservableProperty] private int _row = 1;
    [ObservableProperty] private int _col;
    [ObservableProperty] private string _currentCommand = "";
    [ObservableProperty] private string _mousePosText = "xy-MousePos";
    [ObservableProperty] private string _liveMousePos = "";
    /// <summary>1-basierte Zeile des Scripts, die gerade ausgeführt wird (0 = keine).</summary>
    [ObservableProperty] private int _executingLine;
    [ObservableProperty] private DataTable _table = new();

    [ObservableProperty, NotifyPropertyChangedFor(nameof(IsIdle))] private bool _isRunning;
    [ObservableProperty, NotifyPropertyChangedFor(nameof(IsIdle))] private bool _isRecording;
    [ObservableProperty] private string _recordingStatus = "";
    public bool IsIdle => !IsRunning && !IsRecording;

    // ---- Einstellungen --------------------------------------------------------------------

    [ObservableProperty] private double _keyDelaySeconds;
    [ObservableProperty] private double _windowWaitSeconds;
    [ObservableProperty] private int _windowRetries;
    [ObservableProperty] private double _startDelaySeconds;
    [ObservableProperty] private bool _reportWindowNotFound;
    [ObservableProperty] private bool _alwaysOnTop;
    [ObservableProperty] private int _themeIndex;

    public string ThemeName => ThemeNames[Math.Clamp(ThemeIndex, 0, ThemeNames.Length - 1)];

    partial void OnThemeIndexChanged(int value) => OnPropertyChanged(nameof(ThemeName));

    public string WindowTitle =>
        ScriptPath == "" ? AppName : $"{AppName} - {Path.GetFileName(ScriptPath)}{(ScriptDirty ? " *" : "")}";

    public string PositionText => _sheet.RowCount <= 1
        ? T("Pos_Keine")
        : F("Pos", Row, Col, _sheet.RowCount - 1);

    partial void OnScriptPathChanged(string value) => OnPropertyChanged(nameof(WindowTitle));
    partial void OnScriptDirtyChanged(bool value) => OnPropertyChanged(nameof(WindowTitle));
    partial void OnRowChanged(int value) => OnPropertyChanged(nameof(PositionText));
    partial void OnColChanged(int value) => OnPropertyChanged(nameof(PositionText));

    partial void OnScriptTextChanged(string value)
    {
        if (!_loadingScript) ScriptDirty = true;
    }

    // ---- Start / Ende ---------------------------------------------------------------------

    /// <summary>Lädt beim Programmstart das übergebene oder zuletzt benutzte Script samt Datentabelle.</summary>
    public void Startup(string? scriptArgument)
    {
        var script = !string.IsNullOrWhiteSpace(scriptArgument) ? scriptArgument : _lastScript;
        string? include = null;
        if (script != "" && File.Exists(script)) include = LoadScript(script);
        var data = include ?? _lastData;
        if (!string.IsNullOrEmpty(data) && File.Exists(data)) LoadData(data);
    }

    /// <summary>Fragt ggf. nach Speichern. false = Beenden abbrechen.</summary>
    public bool ConfirmClose()
    {
        if (ScriptDirty)
        {
            var a = _dialogs.AskYesNoCancel(T("Frage_ScriptAendern"), T("Titel_Aenderungen"));
            if (a == AskResult.Cancel) return false;
            if (a == AskResult.Yes && !SaveScriptCore(false)) return false;
        }
        if (DataDirty)
        {
            var a = _dialogs.AskYesNoCancel(T("Frage_DatenAendern"), T("Titel_Aenderungen"));
            if (a == AskResult.Cancel) return false;
            if (a == AskResult.Yes && !SaveDataCore(false)) return false;
        }
        RegistrySettings.Save(CurrentSettings());
        return true;
    }

    private AppSettings CurrentSettings() => new()
    {
        LastScript = _lastScript,
        LastData = _lastData,
        StartDelaySeconds = StartDelaySeconds,
        KeyDelaySeconds = KeyDelaySeconds,
        WindowWaitSeconds = WindowWaitSeconds,
        WindowRetries = WindowRetries,
        ReportWindowNotFound = ReportWindowNotFound,
        AlwaysOnTop = AlwaysOnTop,
        Theme = ThemeName,
        Language = _language,
    };

    // ---- Script ---------------------------------------------------------------------------

    [RelayCommand]
    private void OpenScript()
    {
        var path = _dialogs.OpenFile(T("Dlg_ScriptLaden"), T("Filter_Script"));
        if (path == null) return;
        var include = LoadScript(path);
        if (include != null && File.Exists(include) && (!DataDirty || _dialogs.AskYesNo(T("Frage_TabelleErsetzen"), AppName)))
            LoadData(include);
    }

    /// <returns>Datendatei aus <c>'INCLUDE</c> oder null.</returns>
    private string? LoadScript(string path)
    {
        try
        {
            var text = File.ReadAllText(path, FileEncoding.Ansi);
            _loadingScript = true;
            ScriptText = text;
            _loadingScript = false;
            ScriptPath = path;
            _lastScript = path;
            ScriptDirty = false;
            var include = new ScriptProgram(text).IncludeFile;
            return string.IsNullOrEmpty(include) ? null : ScriptProgram.ResolveInclude(path, include);
        }
        catch (Exception ex)
        {
            _loadingScript = false;
            _dialogs.Error(ex.Message, T("Fehler_Laden"));
            return null;
        }
    }

    [RelayCommand] private void SaveScript() => SaveScriptCore(false);
    [RelayCommand] private void SaveScriptAs() => SaveScriptCore(true);

    private bool SaveScriptCore(bool askName)
    {
        var path = ScriptPath;
        if (askName || path == "")
        {
            path = _dialogs.SaveFile(T("Dlg_ScriptSpeichern"), T("Filter_Script"), ScriptPath == "" ? null : ScriptPath, "fil") ?? "";
            if (path == "") return false;
        }
        try
        {
            File.WriteAllText(path, ScriptText.TrimEnd('\r', '\n') + "\r\n", FileEncoding.Ansi);
            ScriptPath = path;
            _lastScript = path;
            ScriptDirty = false;
            return true;
        }
        catch (Exception ex)
        {
            _dialogs.Error(ex.Message, T("Fehler_Speichern"));
            return false;
        }
    }

    // ---- Daten ----------------------------------------------------------------------------

    [RelayCommand]
    private void OpenData()
    {
        var path = _dialogs.OpenFile(T("Dlg_DatenLaden"), T("Filter_Daten"));
        if (path != null) LoadData(path);
    }

    private void LoadData(string path)
    {
        try
        {
            SetSheet(DataSheet.Load(path));
            DataPath = path;
            _lastData = path;
            DataDirty = false;
        }
        catch (Exception ex)
        {
            _dialogs.Error(ex.Message, T("Fehler_Laden"));
        }
    }

    [RelayCommand]
    private void ImportExcel()
    {
        var path = _dialogs.OpenFile(T("Dlg_ExcelLaden"), "Excel (*.xlsx;*.xls)|*.xlsx;*.xls");
        if (path == null) return;
        try
        {
            SetSheet(ExcelImporter.Load(path));
            DataPath = Path.ChangeExtension(path, ".txt");
            DataDirty = true;
            if (_dialogs.AskYesNo(F("Frage_ImportSpeichern", DataPath), AppName)) SaveDataCore(false);
        }
        catch (Exception ex)
        {
            _dialogs.Error(ex.Message, T("Fehler_Excel"));
        }
    }

    [RelayCommand] private void SaveData() => SaveDataCore(false);
    [RelayCommand] private void SaveDataAs() => SaveDataCore(true);

    private bool SaveDataCore(bool askName)
    {
        var path = DataPath;
        if (askName || path == "")
        {
            path = _dialogs.SaveFile(T("Dlg_DatenSpeichern"), T("Filter_Daten"), DataPath == "" ? null : DataPath, "txt") ?? "";
            if (path == "") return false;
        }
        try
        {
            _sheet.Save(path);
            DataPath = path;
            _lastData = path;
            DataDirty = false;
            return true;
        }
        catch (Exception ex)
        {
            _dialogs.Error(ex.Message, T("Fehler_Speichern"));
            return false;
        }
    }

    private void SetSheet(DataSheet sheet)
    {
        _sheet = sheet;
        _interpreter.Sheet = sheet;
        Row = 1;
        Col = 0;
        RebuildTable();
    }

    private void RebuildTable()
    {
        var t = new DataTable();
        for (int c = 0; c < _sheet.ColumnCount; c++) t.Columns.Add("C" + c, typeof(string));
        for (int r = 1; r < _sheet.RowCount; r++)
        {
            var values = new object[_sheet.ColumnCount];
            for (int c = 0; c < values.Length; c++) values[c] = _sheet.Get(r, c);
            t.Rows.Add(values);
        }
        Table = t;
        OnPropertyChanged(nameof(PositionText));
    }

    /// <summary>Wird von der Tabelle aufgerufen, wenn eine Zelle bearbeitet wurde.</summary>
    public void CellEdited(int row, int col, string value)
    {
        _sheet.Set(row, col, value);
        DataDirty = true;
    }

    /// <summary>Wird von der Tabelle aufgerufen, wenn der Benutzer eine Zelle anklickt.</summary>
    public void UserSelected(int row, int col)
    {
        if (IsRunning) return;
        Row = row;
        Col = col;
    }

    public void GoToRow(string text)
    {
        int r = (int)VbText.Val(text);
        Row = Math.Clamp(r, 1, Math.Max(_sheet.RowCount - 1, 1));
    }

    // ---- Ausführen ------------------------------------------------------------------------

    [RelayCommand(CanExecute = nameof(IsIdle))] private Task RunRow() => RunAsync(all: false);
    [RelayCommand(CanExecute = nameof(IsIdle))] private Task RunAll() => RunAsync(all: true);

    partial void OnIsRunningChanged(bool value) => NotifyRunCommands();
    partial void OnIsRecordingChanged(bool value) => NotifyRunCommands();

    private void NotifyRunCommands()
    {
        RunRowCommand.NotifyCanExecuteChanged();
        RunAllCommand.NotifyCanExecuteChanged();
        RecordCommand.NotifyCanExecuteChanged();
    }

    [RelayCommand]
    public void Stop()
    {
        if (_cts is { IsCancellationRequested: false })
        {
            _cts.Cancel();
            AddLog("--- STOP ---");
        }
    }

    private async Task RunAsync(bool all)
    {
        if (IsRunning) return;
        _interpreter.Program = new ScriptProgram(ScriptText);
        _interpreter.Sheet = _sheet;
        _interpreter.Settings = new ScriptSettings
        {
            StartDelaySeconds = StartDelaySeconds,
            KeyDelaySeconds = KeyDelaySeconds,
            WindowWaitSeconds = WindowWaitSeconds,
            WindowRetries = WindowRetries,
            ReportWindowNotFound = ReportWindowNotFound,
        };
        _interpreter.Row = Math.Max(Row, 1);
        _interpreter.Col = Col;

        _cts = new CancellationTokenSource();
        IsRunning = true;
        AddLog(F(all ? "Log_Schleife" : "Log_Zeile", Row));
        RunOutcome outcome;
        string? error = null;
        try
        {
            outcome = all ? await _interpreter.RunAllAsync(_cts.Token) : await _interpreter.RunRowAsync(_cts.Token);
        }
        catch (Exception ex)
        {
            outcome = RunOutcome.Stopped;
            error = ex.Message;
        }
        finally
        {
            ExecutingLine = 0;
            IsRunning = false;
            _cts.Dispose();
            _cts = null;
        }
        Row = _interpreter.Row;
        Col = _interpreter.Col;
        var last = CurrentCommand;
        var reason = error ?? _interpreter.StopReason;
        SetStatus(outcome switch
        {
            RunOutcome.Halted => () => F("Status_Haltepunkt", last),
            RunOutcome.Stopped when reason != null => () => F("Status_AbbruchGrund", reason, last),
            RunOutcome.Stopped => () => F("Status_Abbruch", last),
            _ => () => F("Status_Fertig", last),
        });
        AddLog(CurrentCommand);

        // Meldungen erst jetzt anzeigen: während des Laufs wäre das Fenster hinter dem Zielprogramm
        // versteckt und würde den Lauf blockieren
        if (error != null) _pendingMessages.Add((error, true));
        var messages = _pendingMessages.ToArray();
        _pendingMessages.Clear();
        foreach (var (text, isError) in messages) ShowMessage(text, isError);
    }

    private readonly List<(string Text, bool IsError)> _pendingMessages = [];

    private void ShowMessage(string text, bool isError)
    {
        if (isError) _dialogs.Error(text, AppName); else _dialogs.Info(text, AppName);
    }

    private void OnCommandStarting(int index, string line)
    {
        ExecutingLine = index + 1;
        _status = null;
        CurrentCommand = line;
        if (line != "" && !line.StartsWith('\'') && !line.StartsWith('#')) AddLog(line);
    }

    // ---- Aufzeichnung ---------------------------------------------------------------------

    /// <summary>Die Aufzeichnung beginnt (nach der Wartezeit); die Ansicht legt die Einfügezeile an.</summary>
    public event Action? RecordingStarted;
    /// <summary>Text der gerade entstehenden Scriptzeile ("" = leer).</summary>
    public event Action<string>? RecordingLineChanged;
    /// <summary>Eine Scriptzeile ist fertig; die Ansicht beginnt danach eine neue.</summary>
    public event Action<string>? RecordingLineCompleted;
    /// <summary>Aufzeichnung beendet (3× Strg, STOP oder Fehler).</summary>
    public event Action? RecordingEnded;

    /// <summary>
    /// Zeichnet Tastatureingaben in anderen Anwendungen als k-Zeilen auf. Vorher gilt die
    /// „Wartezeit bei Start“; Ende mit 3× Strg oder STOP.
    /// </summary>
    [RelayCommand(CanExecute = nameof(IsIdle))]
    private async Task Record()
    {
        if (!IsIdle) return;
        _cts = new CancellationTokenSource();
        IsRecording = true;
        AddLog(T("Log_Aufzeichnung"));
        int lines = 0;
        KeyboardHook? hook = null;
        KeyRecorder? recorder = null;
        try
        {
            if (StartDelaySeconds > 0)
            {
                RecordingStatus = F("Rec_StartetIn", StartDelaySeconds);
                await Task.Delay(TimeSpan.FromSeconds(StartDelaySeconds), _cts.Token);
            }

            recorder = new KeyRecorder();
            var finished = new TaskCompletionSource();
            recorder.CurrentLineChanged += line => RecordingLineChanged?.Invoke(line);
            recorder.LineCompleted += line =>
            {
                lines++;
                AddLog(line);
                RecordingLineCompleted?.Invoke(line);
            };
            recorder.Finished += () => finished.TrySetResult();

            RecordingStarted?.Invoke();

            // Fenstertitel als Kommentar; ist noch HS-Winfiller+ im Vordergrund, beim ersten Tastendruck nachholen
            bool titleWritten = false;
            void WriteWindowTitle()
            {
                if (Win32WindowService.ForegroundTitle() is not { } title) return;
                titleWritten = true;
                var line = KeyRecorder.WindowLine(title);
                lines++;
                AddLog(line);
                RecordingLineCompleted?.Invoke(line);
            }
            WriteWindowTitle();

            hook = new KeyboardHook();
            hook.KeyPressed += (vk, mods, text) =>
            {
                if (!titleWritten) WriteWindowTitle();
                recorder.KeyDown(vk, mods, text);
            };
            RecordingStatus = T("Rec_Laeuft");
            using (_cts.Token.Register(() => finished.TrySetResult()))
                await finished.Task;

            // bei STOP: bereits getippten Text als letzte Zeile übernehmen
            if (recorder.CurrentLine is { Length: > 0 } rest)
            {
                lines++;
                AddLog(rest);
                RecordingLineCompleted?.Invoke(rest);
            }
        }
        catch (OperationCanceledException)
        {
            // STOP während der Wartezeit
        }
        catch (Exception ex)
        {
            _dialogs.Error(ex.Message, T("Fehler_Aufzeichnung"));
        }
        finally
        {
            hook?.Dispose();
            _cts.Dispose();
            _cts = null;
            RecordingStatus = "";
            IsRecording = false;
            RecordingEnded?.Invoke();
        }
        AddLog(F("Log_AufzeichnungEnde", lines));
    }

    // ---- Protokoll ------------------------------------------------------------------------

    private void AddLog(string text)
    {
        Log.Add($"{DateTime.Now:HH:mm:ss}  {text}");
        while (Log.Count > MaxLogEntries) Log.RemoveAt(0);
    }

    [RelayCommand] private void ClearLog() => Log.Clear();

    [RelayCommand]
    private void SaveLog()
    {
        var path = _dialogs.SaveFile(T("Dlg_ProtokollSpeichern"), T("Filter_Text"), T("Datei_Protokoll"), "txt");
        if (path != null) File.WriteAllLines(path, Log);
    }

    // ---- Maus-Position --------------------------------------------------------------------

    /// <summary>Merkt die aktuelle Mausposition (Schaltfläche M, Alt+M).</summary>
    [RelayCommand]
    private void CaptureMouse()
    {
        MousePosText = FormatMouse();
        AddLog(F("Log_Maus", MousePosText));
    }

    /// <summary>Wird zyklisch aufgerufen, um die Mausposition live anzuzeigen.</summary>
    public void UpdateLiveMouse() => LiveMousePos = FormatMouse();

    private static string FormatMouse()
    {
        var (x, y) = Win32Mouse.GetScriptPosition();
        return $"{x:0000}/{y:0000}";
    }

    // ---- IUserNotifier --------------------------------------------------------------------

    void IUserNotifier.Message(string text, bool isError)
    {
        AddLog("! " + text);
        if (IsRunning) _pendingMessages.Add((text, isError));   // nach Laufende anzeigen
        else ShowMessage(text, isError);
    }

    void IUserNotifier.Beep() => System.Media.SystemSounds.Beep.Play();
}

