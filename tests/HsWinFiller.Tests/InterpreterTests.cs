using HubeSoft.Design;
using HsWinFiller.Core;

namespace HsWinFiller.Tests;

public class InterpreterTests
{
    public InterpreterTests() => Sprache.Setzen("de");   // die Prüfungen erwarten deutsche Meldungen

    private sealed class Fakes : IKeyboard, IMouse, IWindowService, IProcessLauncher, IUserNotifier, IDelay
    {
        public List<string> Log { get; } = [];
        public List<string> Messages { get; } = [];
        public HashSet<string> OpenWindows { get; } = [];

        public Task SendAsync(string keys, bool wait, CancellationToken ct) { Log.Add(keys); return Task.CompletedTask; }
        public Task ClickAsync(int x, int y, bool dbl, CancellationToken ct) { Log.Add($"{(dbl ? "dbl" : "click")} {x}/{y}"); return Task.CompletedTask; }
        public string? FindWindow(string title, bool exact) =>
            OpenWindows.FirstOrDefault(w => exact ? w == title : w.Contains(title));
        public bool Activate(string fullTitle) { Log.Add("activate " + fullTitle); return true; }
        public void Start(string commandLine) => Log.Add("run " + commandLine);
        public void Message(string text, bool isError) => Messages.Add(text);
        public void Beep() => Log.Add("beep");
        public Task DelayAsync(TimeSpan time, CancellationToken ct)
        {
            if (time.TotalSeconds >= 1) Log.Add($"wait {time.TotalSeconds}");
            return Task.CompletedTask;
        }
    }

    private static (ScriptInterpreter Interp, Fakes F) Make(string script, string data)
    {
        var f = new Fakes();
        var sheet = DataSheet.Parse(data);
        var interp = new ScriptInterpreter(sheet, new ScriptProgram(script), f, f, f, f, f, f);
        return (interp, f);
    }

    [Fact]
    public async Task StartDelayOnlyOnceBeforeFirstCommand()
    {
        var (i, f) = Make("S0", "a\r\nb\r\n");
        i.Settings = new ScriptSettings { StartDelaySeconds = 3 };
        await i.RunAllAsync(default);
        Assert.Equal(["wait 3", "a", "b"], f.Log);

        var (j, g) = Make("S0", "a\r\nb\r\n");
        j.Settings = new ScriptSettings { StartDelaySeconds = 2 };
        await j.RunRowAsync(default);
        Assert.Equal(["wait 2", "a"], g.Log);
    }

    [Fact]
    public async Task HashLineFromRecordingIsComment()
    {
        var (i, f) = Make(KeyRecorder.WindowLine("Rechner") + "\r\nk1\r\n", "");
        f.OpenWindows.Add("Rechner");
        await i.RunRowAsync(default);
        Assert.Equal(["1"], f.Log);   // kein "activate", keine Fehlermeldung
        Assert.Empty(f.Messages);
    }

    [Fact]
    public async Task SendsColumnsOfEachRow()
    {
        var (i, f) = Make("S0\r\nK{TAB}\r\nS1\r\n", "a\tb\r\nc\td\r\n");
        Assert.Equal(RunOutcome.Completed, await i.RunAllAsync(default));
        Assert.Equal(["a", "{TAB}", "b", "c", "{TAB}", "d"], f.Log);
    }

    [Fact]
    public async Task SingleRunAdvancesRowByOne()
    {
        var (i, f) = Make("S0", "a\r\nb\r\n");
        await i.RunRowAsync(default);
        Assert.Equal(2, i.Row);
        Assert.Equal(["a"], f.Log);
    }

    [Fact]
    public async Task SPlusIsEscaped()
    {
        var (i, f) = Make("S0", "a+b+c");
        await i.RunRowAsync(default);
        Assert.Equal(["a{+}b{+}c"], f.Log);
    }

    [Fact]
    public async Task FailedConditionSkipsRestOfRowOnly()
    {
        var (i, f) = Make("X00>5\r\nS0\r\n", "3\r\n9\r\n");
        await i.RunAllAsync(default);
        Assert.Equal(["9"], f.Log);
    }

    [Fact]
    public async Task StringConditionAndUnequalOperator()
    {
        var (i, f) = Make("x00<>abc\r\nS0", "abc\r\nxyz\r\n");
        await i.RunAllAsync(default);
        Assert.Equal(["xyz"], f.Log);
    }

    [Fact]
    public async Task YSkipsOnlyNextLine()
    {
        var (i, f) = Make("Y00>5\r\nKa\r\nKb", "3\r\n9\r\n");
        await i.RunAllAsync(default);
        Assert.Equal(["b", "a", "b"], f.Log);
    }

    [Fact]
    public async Task AlternativeValueUsedWhenCellEmpty()
    {
        var (i, f) = Make("A00leer", "\tx\r\nv\tx\r\n");
        await i.RunAllAsync(default);
        Assert.Equal(["leer", "v"], f.Log);
    }

    [Fact]
    public async Task VariablesStoreAndSend()
    {
        var (i, f) = Make("Q03Hallo\r\nD03", "x");
        await i.RunRowAsync(default);
        Assert.Equal(["Hallo"], f.Log);
    }

    [Fact]
    public async Task VariableCondition()
    {
        var (i, f) = Make("Q01b\r\nq00=01\r\nKyes", "b\r\nc\r\n");
        await i.RunAllAsync(default);
        Assert.Equal(["yes"], f.Log);
    }

    [Fact]
    public async Task FixedCellDoesNotMoveRow()
    {
        var (i, f) = Make("V0100\r\nS0", "h\r\nd\r\n");   // Zeile 1 = erste Datenzeile
        await i.RunRowAsync(default);
        Assert.Equal(["h", "h"], f.Log);
        Assert.Equal(2, i.Row);
    }

    [Fact]
    public async Task RepeatSendsExactlyNTimes()
    {
        var (i, f) = Make("J00{F7}", "3");
        await i.RunRowAsync(default);
        Assert.Equal(["{F7}", "{F7}", "{F7}"], f.Log);
    }

    [Fact]
    public async Task LabelsAndGoto()
    {
        var (i, f) = Make("Ka\r\nGEnde\r\nKb\r\n:Ende\r\nKc", "x");
        await i.RunRowAsync(default);
        Assert.Equal(["a", "c"], f.Log);
    }

    [Fact]
    public async Task MissingLabelStops()
    {
        var (i, f) = Make("GNix", "x");
        Assert.Equal(RunOutcome.Stopped, await i.RunRowAsync(default));
        Assert.Contains("Sprungmarke :Nix nicht gefunden!", f.Messages);
    }

    [Fact]
    public async Task RowJump()
    {
        var (i, f) = Make("S0\r\nZ+1", "1\r\n2\r\n3\r\n4\r\n");
        await i.RunAllAsync(default);
        Assert.Equal(["1", "3"], f.Log);   // Z+1 + automatischer Vorlauf = 2 Zeilen weiter
    }

    [Fact]
    public async Task BreakpointHaltsWithoutAdvancing()
    {
        var (i, f) = Make("Ka\r\nH\r\nKb", "x\r\ny\r\n");
        Assert.Equal(RunOutcome.Halted, await i.RunAllAsync(default));
        Assert.Equal(1, i.Row);
        Assert.Equal(["a"], f.Log);
    }

    [Fact]
    public async Task StopAtRowNumber()
    {
        var (i, f) = Make("N2\r\nS0", "1\r\n2\r\n3\r\n");
        Assert.Equal(RunOutcome.Stopped, await i.RunAllAsync(default));
        Assert.Equal(["1", "2"], f.Log);
    }

    [Fact]
    public async Task MouseAndRun()
    {
        var (i, f) = Make("M0012/0123\r\nm0001/0002\r\nRcalc.exe", "x");
        await i.RunRowAsync(default);
        Assert.Equal(["click 12/123", "dbl 1/2", "run calc.exe"], f.Log);
    }

    [Fact]
    public async Task WindowWaitActivatesFullTitle()
    {
        var (i, f) = Make("fRechner\r\nKa", "x");
        f.OpenWindows.Add("Rechner - Test");
        await i.RunRowAsync(default);
        Assert.Equal(["activate Rechner - Test", "a"], f.Log);
    }

    [Theory]
    [InlineData("fGibtEsNicht")]
    [InlineData("FGibtEsNicht")]
    [InlineData("WGibtEsNicht")]
    [InlineData("wGibtEsNicht")]
    public async Task WindowNotFoundStopsWithMessageOnlyWhenReporting(string command)
    {
        var (i, f) = Make(command + "\r\nKa", "x\r\ny\r\n");
        i.Settings = new ScriptSettings { ReportWindowNotFound = true, WindowRetries = 2 };
        Assert.Equal(RunOutcome.Stopped, await i.RunAllAsync(default));   // Schleife endet sofort
        Assert.Contains("Fenster nicht gefunden (GibtEsNicht)", f.Messages);
        Assert.Equal("Fenster nicht gefunden (GibtEsNicht)", i.StopReason);
        Assert.DoesNotContain("a", f.Log);
        Assert.Equal(2, i.Row);
    }

    [Theory]
    [InlineData("fGibtEsNicht")]
    [InlineData("FGibtEsNicht")]
    [InlineData("WGibtEsNicht")]
    public async Task WindowNotFoundStopsSilentlyWithoutReporting(string command)
    {
        var (i, f) = Make(command + "\r\nKa", "x\r\ny\r\n");
        i.Settings = new ScriptSettings { ReportWindowNotFound = false, WindowRetries = 2 };
        Assert.Equal(RunOutcome.Stopped, await i.RunAllAsync(default));
        Assert.Empty(f.Messages);
        Assert.Equal("Fenster nicht gefunden (GibtEsNicht)", i.StopReason);
        Assert.DoesNotContain("a", f.Log);
    }

    [Fact]
    public async Task LoopEndsAfterLastRow()
    {
        var (i, f) = Make("S0", "a\r\nb\r\nc\r\n");
        Assert.Equal(RunOutcome.Completed, await i.RunAllAsync(default));
        Assert.Equal(["a", "b", "c"], f.Log);
        Assert.True(i.IsFinished);
        Assert.Null(i.StopReason);
        Assert.Equal(["Letzte Zeile der Tabelle wurde abgearbeitet!"], f.Messages);
    }

    [Fact]
    public async Task RunsScriptWithoutDataTable()
    {
        var (i, f) = Make("P1\r\nk2,1{ENTER}\r\nS0", "");
        Assert.Equal(RunOutcome.Completed, await i.RunRowAsync(default));
        Assert.Equal(RunOutcome.Completed, await i.RunAllAsync(default));
        Assert.Equal(["wait 1", "2,1{ENTER}", "", "wait 1", "2,1{ENTER}", ""], f.Log);
        Assert.Empty(f.Messages);
    }

    [Fact]
    public async Task CancellationStops()
    {
        var (i, f) = Make("Ka\r\nKb", "x\r\ny\r\n");
        using var cts = new CancellationTokenSource();
        await cts.CancelAsync();
        Assert.Equal(RunOutcome.Stopped, await i.RunAllAsync(cts.Token));
        Assert.Empty(f.Log);
    }
}

