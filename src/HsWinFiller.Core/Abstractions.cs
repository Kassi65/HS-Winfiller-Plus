namespace HsWinFiller.Core;

/// <summary>Sendet Tasten im VB6-SendKeys-Format (z.B. "Hallo{TAB}+A").</summary>
public interface IKeyboard
{
    /// <param name="wait">true = warten, bis die Tasten verarbeitet sind (SendKeys ..., True).</param>
    Task SendAsync(string keys, bool wait, CancellationToken ct);
}

public interface IMouse
{
    /// <summary>Absolute Bildschirmkoordinaten.</summary>
    Task ClickAsync(int x, int y, bool doubleClick, CancellationToken ct);
}

public interface IWindowService
{
    /// <summary>Liefert den vollen Titel des ersten passenden Fensters oder null.</summary>
    /// <param name="exact">true = Titel muss exakt gleich sein, false = Teilstring.</param>
    string? FindWindow(string title, bool exact);

    bool Activate(string fullTitle);
}

public interface IProcessLauncher
{
    void Start(string commandLine);
}

/// <summary>Meldungen an den Benutzer (MsgBox/Beep im Original).</summary>
public interface IUserNotifier
{
    void Message(string text, bool isError);
    void Beep();
}

/// <summary>Wartezeiten, austauschbar für Tests.</summary>
public interface IDelay
{
    Task DelayAsync(TimeSpan time, CancellationToken ct);
}

public sealed class TaskDelay : IDelay
{
    public Task DelayAsync(TimeSpan time, CancellationToken ct) =>
        time <= TimeSpan.Zero ? Task.CompletedTask : Task.Delay(time, ct);
}

public sealed record ScriptSettings
{
    /// <summary>Pause vor dem ersten Befehl eines Laufs (Zeilenweise / als Schleife) in Sekunden.</summary>
    public double StartDelaySeconds { get; init; }
    /// <summary>Pause nach Tastenbefehlen k/J in Sekunden (txtWarteKey).</summary>
    public double KeyDelaySeconds { get; init; } = 0.3;
    /// <summary>Pause bei verzögerter Fenstersuche in Sekunden (FWarte).</summary>
    public double WindowWaitSeconds { get; init; } = 0.5;
    /// <summary>Anzahl Suchzyklen je Warteschwelle bei Befehl F (fWarte1).</summary>
    public int WindowRetries { get; init; } = 50;
    /// <summary>Meldung, wenn ein mit F gesuchtes Fenster nicht erscheint (FCheck1).</summary>
    public bool ReportWindowNotFound { get; init; }
}
