using HsWinFiller.Core;

namespace HsWinFiller.Tests;

public class KeyRecorderTests
{
    private const int Tab = 0x09, Enter = 0x0D, Ctrl = 0xA2, Shift = 0xA0, Pause = 0x13;

    private sealed class Recording
    {
        public KeyRecorder Recorder { get; } = new();
        public List<string> Lines { get; } = [];
        public bool Finished { get; private set; }

        public Recording()
        {
            Recorder.LineCompleted += Lines.Add;
            Recorder.Finished += () => Finished = true;
        }

        public Recording Type(string text)
        {
            // VK ist für Zeichen egal, solange es keine Sondertaste ist ("(" hätte sonst 0x28 = Pfeil runter)
            foreach (var c in text) Recorder.KeyDown(0x41, KeyModifiers.None, c.ToString());
            return this;
        }

        public Recording Key(int vk, KeyModifiers mods = KeyModifiers.None, string? text = null)
        {
            Recorder.KeyDown(vk, mods, text);
            return this;
        }
    }

    [Fact]
    public void SpecialKeyCompletesLine()
    {
        var r = new Recording().Type("Hallo").Key(Tab, text: "\t").Type("Welt");
        Assert.Equal(["kHallo{TAB}"], r.Lines);
        Assert.Equal("kWelt", r.Recorder.CurrentLine);
    }

    [Fact]
    public void SpecialKeyAloneIsOwnLine()
    {
        var r = new Recording().Key(0x28).Key(0x28).Key(0x08, text: "\b");
        Assert.Equal(["k{DOWN}", "k{DOWN}", "k{BS}"], r.Lines);
    }

    [Fact]
    public void SendKeysCharactersAreEscaped()
    {
        var r = new Recording().Type("1+1 (x)").Key(Enter, text: "\r");
        Assert.Equal(["k1{+}1 {(}x{)}{ENTER}"], r.Lines);
    }

    [Fact]
    public void CtrlAndAltCombinations()
    {
        var r = new Recording()
            .Key(Ctrl).Key('C', KeyModifiers.Ctrl, "\u0003")
            .Key(Shift).Key(Tab, KeyModifiers.Shift, "\t")
            .Key(0x73, KeyModifiers.Alt)
            .Key('S', KeyModifiers.Ctrl | KeyModifiers.Shift);
        Assert.Equal(["k^c", "k+{TAB}", "k%{F4}", "k+^s"], r.Lines);
        Assert.False(r.Finished);
    }

    [Fact]
    public void AltGrCharacterIsText()
    {
        var r = new Recording().Type("a").Key('Q', KeyModifiers.Ctrl | KeyModifiers.Alt, "@").Type("b");
        Assert.Empty(r.Lines);
        Assert.Equal("ka@b", r.Recorder.CurrentLine);
    }

    [Fact]
    public void ThreeCtrlFinishAndFlushPendingText()
    {
        var r = new Recording().Type("abc").Key(Ctrl).Key(Ctrl).Key(Ctrl).Type("zu spät");
        Assert.True(r.Finished);
        Assert.True(r.Recorder.IsFinished);
        Assert.Equal(["kabc"], r.Lines);
        Assert.Equal("", r.Recorder.CurrentLine);
    }

    [Fact]
    public void OtherKeyBetweenCtrlResetsCounter()
    {
        var r = new Recording().Key(Ctrl).Type("a").Key(Ctrl).Key(Ctrl);
        Assert.False(r.Finished);
        r.Key(Ctrl);
        Assert.True(r.Finished);
        Assert.Equal(["ka"], r.Lines);
    }

    [Fact]
    public void EmergencyStopKeysAreIgnored()
    {
        var r = new Recording().Key(Pause).Key('X', KeyModifiers.Ctrl | KeyModifiers.Alt);
        Assert.Empty(r.Lines);
        Assert.Equal("", r.Recorder.CurrentLine);
    }

    [Fact]
    public void RecordedLineReplaysSameKeys()
    {
        var r = new Recording().Type("a+b~{").Key(0x23, KeyModifiers.Shift);
        var strokes = SendKeysParser.Parse(r.Lines.Single()[1..]);
        Assert.Equal("a+b~{", new string(strokes.Take(5).Select(s => s.Char!.Value).ToArray()));
        Assert.Equal(new KeyStroke(KeyModifiers.Shift, null, 0x23), strokes[5]);
    }
}
