using static HsWinFiller.Core.VbText;

namespace HsWinFiller.Core;

public enum RunOutcome
{
    /// <summary>Datenzeile(n) vollständig abgearbeitet.</summary>
    Completed,
    /// <summary>Haltepunkt (H) erreicht, die aktuelle Zeile bleibt stehen.</summary>
    Halted,
    /// <summary>Durch STOP oder einen Fehler (N, F, G, ...) abgebrochen.</summary>
    Stopped,
}

/// <summary>
/// Führt ein <see cref="ScriptProgram"/> zeilenweise über die Zeilen einer <see cref="DataSheet"/> aus.
/// Ersetzt die beiden kopierten Interpreter (cmdZeile_Click / cmdSchleife_Click) des VB6-Originals.
/// </summary>
public sealed class ScriptInterpreter(
    DataSheet sheet,
    ScriptProgram program,
    IKeyboard keyboard,
    IMouse mouse,
    IWindowService windows,
    IProcessLauncher launcher,
    IUserNotifier notifier,
    IDelay delay,
    ScriptSettings? settings = null)
{
    private const int PollMs = 20;
    /// <summary>Einstellungen, jederzeit änderbar (Wartezeiten usw.).</summary>
    public ScriptSettings Settings { get; set; } = settings ?? new();
    private readonly string[] _vars = new string[100];
    private string _lastWindow = "";

    /// <summary>Austauschbar, wenn ein anderes Script/eine andere Tabelle geladen wird (interne Variablen bleiben erhalten).</summary>
    public DataSheet Sheet { get => sheet; set => sheet = value; }
    public ScriptProgram Program { get => program; set => program = value; }

    /// <summary>Aktuelle Datenzeile (1 = erste Datenzeile; Zeile 0 ist die Kopfzeile).</summary>
    public int Row { get; set; } = 1;
    public int Col { get; set; }

    /// <summary>Wird vor jedem Befehl aufgerufen (Anzeige "aktueller Befehl").</summary>
    public event Action<int, string>? CommandStarting;
    /// <summary>Wird aufgerufen, wenn sich Zeile/Spalte ändern.</summary>
    public event Action<int, int>? PositionChanged;
    /// <summary>Wird vor der Wartezeit bei Start aufgerufen (Argument: Sekunden).</summary>
    public event Action<double>? StartDelayBegins;

    /// <summary>Grund des letzten Abbruchs durch einen Befehl (Fenster nicht gefunden, N, G ...), sonst null.</summary>
    public string? StopReason { get; private set; }

    public bool IsFinished => Row >= sheet.RowCount;

    /// <summary>Keine Datentabelle geladen: das Script läuft trotzdem (wie im Original), Spalten sind leer.</summary>
    public bool HasNoData => sheet.RowCount <= 1;

    /// <summary>Arbeitet nur die aktuelle Datenzeile ab (Schaltfläche "Zeile").</summary>
    public async Task<RunOutcome> RunRowAsync(CancellationToken ct)
    {
        StopReason = null;
        if (IsFinished && !HasNoData)
        {
            notifier.Message("Letzte Zeile der Tabelle wurde abgearbeitet!", false);
            return RunOutcome.Completed;
        }
        if (!await StartDelayAsync(ct)) return RunOutcome.Stopped;
        return await RunSingleRowAsync(ct);
    }

    /// <summary>Arbeitet alle Datenzeilen ab der aktuellen ab (Schaltfläche "Schleife").</summary>
    public async Task<RunOutcome> RunAllAsync(CancellationToken ct)
    {
        StopReason = null;
        if (!await StartDelayAsync(ct)) return RunOutcome.Stopped;
        if (HasNoData) return await RunSingleRowAsync(ct);
        while (!IsFinished)
        {
            var outcome = await RunSingleRowAsync(ct);
            if (outcome != RunOutcome.Completed) return outcome;
            try { await delay.DelayAsync(TimeSpan.FromMilliseconds(100), ct); }
            catch (OperationCanceledException) { return RunOutcome.Stopped; }
        }
        notifier.Message("Letzte Zeile der Tabelle wurde abgearbeitet!", false);
        return RunOutcome.Completed;
    }

    /// <summary>"Wartezeit bei Start": einmal vor dem ersten Befehl. false = währenddessen abgebrochen.</summary>
    private async Task<bool> StartDelayAsync(CancellationToken ct)
    {
        try
        {
            ct.ThrowIfCancellationRequested();
            if (Settings.StartDelaySeconds <= 0) return true;
            StartDelayBegins?.Invoke(Settings.StartDelaySeconds);
            await Wait(Settings.StartDelaySeconds, ct);
            return true;
        }
        catch (OperationCanceledException)
        {
            return false;
        }
    }

    private async Task<RunOutcome> RunSingleRowAsync(CancellationToken ct)
    {
        var outcome = RunOutcome.Completed;
        try
        {
            outcome = await ExecuteScriptAsync(ct);
        }
        catch (OperationCanceledException)
        {
            outcome = RunOutcome.Stopped;
        }
        if (outcome == RunOutcome.Halted) return outcome;
        if (!HasNoData) Row++;   // wie im Original auch nach Stop/Fehler: nächste Zeile
        Notify();
        return outcome;
    }

    private async Task<RunOutcome> ExecuteScriptAsync(CancellationToken ct)
    {
        var lines = program.Lines;
        for (int pc = 0; pc < lines.Count; pc++)
        {
            ct.ThrowIfCancellationRequested();
            var line = lines[pc];
            CommandStarting?.Invoke(pc, line.Raw);
            var arg = line.Arg;

            switch (line.Code)
            {
                case 'K': await keyboard.SendAsync(arg, true, ct); break;
                case 'k':
                    await keyboard.SendAsync(arg, false, ct);
                    await Wait(Settings.KeyDelaySeconds, ct);
                    break;

                case 'S':
                    SetCol(ValInt(arg));
                    await keyboard.SendAsync(EscapePlus(Cell()), true, ct);
                    break;
                case 's':
                    SetCol(ValInt(arg));
                    await keyboard.SendAsync(Cell(), false, ct);
                    break;
                case 'A':   // Spalte (2 Stellen) + Alternativtext
                    SetCol(ValInt(Mid(arg, 1, 2)));
                    await keyboard.SendAsync(Cell() == "" ? Mid(arg, 3) : Cell(), true, ct);
                    break;
                case 'V':   // feste Zelle Zeile/Spalte (je 2 Stellen), aktuelle Position bleibt
                    await keyboard.SendAsync(sheet.Get(ValInt(Mid(arg, 1, 2)), ValInt(Mid(arg, 3, 2))), true, ct);
                    break;

                case 'Q': _vars[VarIndex(Mid(arg, 1, 2))] = Mid(arg, 3); break;
                case 'D': await keyboard.SendAsync(_vars[VarIndex(Mid(arg, 1, 2))] ?? "", true, ct); break;
                case 'J':   // Jss<Tasten>: Tasten so oft senden, wie in Spalte ss steht
                {
                    SetCol(ValInt(Mid(arg, 1, 2)));
                    int n = ValInt(Cell());
                    for (int i = 0; i < n; i++)
                    {
                        ct.ThrowIfCancellationRequested();
                        await keyboard.SendAsync(Mid(arg, 3), false, ct);
                        await Wait(Settings.KeyDelaySeconds, ct);
                    }
                    break;
                }

                case 'x': case 'X': case 'q':
                    if (!ConditionHolds(line)) return RunOutcome.Completed;   // Rest der Zeile entfällt
                    break;
                case 'y': case 'Y':
                    if (!ConditionHolds(line)) pc++;   // nur die nächste Scriptzeile überspringen
                    break;

                case 'P': case 'p': await Wait(Val(arg), ct); break;
                case 'R': launcher.Start(arg); break;
                case 'M': await mouse.ClickAsync(ValInt(Mid(arg, 1, 4)), ValInt(Mid(arg, 6, 4)), false, ct); break;
                case 'm': await mouse.ClickAsync(ValInt(Mid(arg, 1, 4)), ValInt(Mid(arg, 6, 4)), true, ct); break;

                case 'W': case 'w':
                {
                    // Auto-Fokus ohne Warten; fehlt das Fenster, stoppt das Script (sonst gingen die Tasten ins falsche Fenster)
                    var title = windows.FindWindow(arg, exact: false);
                    if (title == null)
                    {
                        StopReason = $"Fenster nicht gefunden ({arg})";
                        if (Settings.ReportWindowNotFound) notifier.Message(StopReason, true);
                        return RunOutcome.Stopped;
                    }
                    windows.Activate(title);
                    break;
                }
                case 'F':
                    if (!await WaitForWindowAsync(arg, exact: true, ct)) return RunOutcome.Stopped;
                    break;
                case 'f':
                    if (!await WaitForWindowAsync(arg, exact: false, ct)) return RunOutcome.Stopped;
                    break;
                case 'C': case 'c':
                    if (!await WaitWindowClosedAsync(ct)) return RunOutcome.Stopped;
                    break;

                case 'Z':
                    Row = arg.StartsWith('+') ? Row + ValInt(arg[1..]) : ValInt(arg);
                    Notify();
                    break;
                case 'N':
                    if (Row > ValInt(arg))
                    {
                        StopReason = $"Zeilennummer erreicht ({Row})";
                        notifier.Message(StopReason, false);
                        return RunOutcome.Stopped;
                    }
                    break;
                case 'G':
                {
                    int target = program.FindLabel(arg);
                    if (target < 0)
                    {
                        StopReason = $"Sprungmarke :{arg} nicht gefunden!";
                        notifier.Message(StopReason, true);
                        return RunOutcome.Stopped;
                    }
                    pc = target;
                    break;
                }
                case 'H': case 'h':
                    notifier.Message("Haltepunkt gesetzt", false);
                    return RunOutcome.Halted;

                // Kommentar, Marke, 'E' (im Original ohne Wirkung) und Unbekanntes: nichts tun
                default: break;
            }

            await delay.DelayAsync(TimeSpan.FromMilliseconds(PollMs), ct);
        }
        return RunOutcome.Completed;
    }

    // ---- Hilfen ---------------------------------------------------------------------------

    private string Cell() => sheet.Get(Row, Col);

    private void SetCol(int col)
    {
        Col = col;
        Notify();
    }

    private void Notify() => PositionChanged?.Invoke(Row, Col);

    private Task Wait(double seconds, CancellationToken ct) =>
        delay.DelayAsync(TimeSpan.FromSeconds(seconds), ct);

    private static int VarIndex(string s) => Math.Clamp(ValInt(s), 0, 99);

    /// <summary>Im Original wurde nur ein "+" in Spaltentext für SendKeys maskiert; hier alle.</summary>
    private static string EscapePlus(string s) => s.Replace("+", "{+}");

    /// <summary>
    /// Bedingung "ssRW" (Spalte ss, Relation R, Wert W). Relationen: &gt; &lt; = ! (auch &lt;&gt; für ungleich).
    /// x/y = String-, X/Y = numerischer Vergleich, q = Vergleich mit interner Variable.
    /// Unbekannte Relation gilt als erfüllt (wie im Original: kein Abbruch).
    /// </summary>
    private bool ConditionHolds(ScriptLine line)
    {
        var arg = line.Arg;
        SetCol(ValInt(Mid(arg, 1, 2)));
        char rel = Mid(arg, 3, 1) is { Length: 1 } r ? r[0] : '\0';
        string rest = Mid(arg, 4);
        if (rel == '<' && rest.StartsWith('>')) { rel = '!'; rest = rest[1..]; }

        int cmp;
        switch (line.Code)
        {
            case 'X': case 'Y': cmp = Val(Cell()).CompareTo(Val(rest)); break;
            case 'q': cmp = string.CompareOrdinal(Cell(), _vars[VarIndex(Mid(rest, 1, 2))] ?? ""); break;
            default: cmp = string.CompareOrdinal(Cell(), rest); break;
        }
        return rel switch
        {
            '>' => cmp > 0,
            '<' => cmp < 0,
            '=' => cmp == 0,
            '!' => cmp != 0,
            _ => true,
        };
    }

    /// <summary>Wartet auf ein Fenster und aktiviert es. false = nicht gefunden / abgebrochen.</summary>
    private async Task<bool> WaitForWindowAsync(string title, bool exact, CancellationToken ct)
    {
        int retries = exact ? Math.Max(Settings.WindowRetries, 1) : 200;
        for (int attempt = 1; ; attempt++)
        {
            ct.ThrowIfCancellationRequested();
            var found = windows.FindWindow(title, exact);
            if (found != null)
            {
                _lastWindow = found;
                windows.Activate(found);
                await Wait(0.2, ct);
                return true;
            }
            // wie im Original: an den Schwellen zusätzlich "Wartezeit bei F" warten und piepen
            if (attempt == retries || attempt == 2 * retries)
            {
                await Wait(exact ? Settings.WindowWaitSeconds : attempt == retries ? 2 : 5, ct);
                notifier.Beep();
            }
            if (attempt > 3 * retries)
            {
                // Script stoppt immer; ein Meldefenster nur mit "Fehler melden" (für F und f)
                StopReason = $"Fenster nicht gefunden ({title})";
                if (Settings.ReportWindowNotFound) notifier.Message(StopReason, true);
                return false;
            }
            await delay.DelayAsync(TimeSpan.FromMilliseconds(PollMs), ct);
        }
    }

    /// <summary>Wartet, bis das zuletzt mit F/f angesprochene Fenster geschlossen wurde.</summary>
    private async Task<bool> WaitWindowClosedAsync(CancellationToken ct)
    {
        if (_lastWindow == "") return true;
        for (int attempt = 1; windows.FindWindow(_lastWindow, true) != null; attempt++)
        {
            ct.ThrowIfCancellationRequested();
            await delay.DelayAsync(TimeSpan.FromMilliseconds(PollMs), ct);
        }
        return true;
    }
}


