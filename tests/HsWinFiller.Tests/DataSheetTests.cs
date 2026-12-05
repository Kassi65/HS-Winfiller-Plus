using HsWinFiller.Core;

namespace HsWinFiller.Tests;

public class DataSheetTests
{
    [Fact]
    public void ParseAddsHeaderRowAndSkipsEmptyLines()
    {
        var s = DataSheet.Parse("\r\n\r\na\tb\tc\r\n\r\n\t\t\r\nd\te\tf\r\n");
        Assert.Equal(3, s.ColumnCount);
        Assert.Equal(3, s.RowCount);
        Assert.Equal("1", s.Get(0, 1));
        Assert.Equal("e", s.Get(2, 1));
    }

    [Fact]
    public void ShortRowsArePadded_OutOfRangeIsEmpty()
    {
        var s = DataSheet.Parse("a\tb\tc\r\nd\r\n");
        Assert.Equal("", s.Get(2, 2));
        Assert.Equal("", s.Get(9, 9));
    }

    [Fact]
    public void SaveAndLoadRoundTripKeepsColumnCountAndAnsi()
    {
        var path = Path.Combine(Path.GetTempPath(), Guid.NewGuid() + ".txt");
        try
        {
            DataSheet.Parse("Größe\tÄ\r\nb\tc\r\n").Save(path);
            var s = DataSheet.Load(path);
            Assert.Equal(2, s.ColumnCount);
            Assert.Equal("Größe", s.Get(1, 0));
            Assert.Equal(0xF6, File.ReadAllBytes(path)[2]);   // ö als CP1252-Byte
        }
        finally { File.Delete(path); }
    }

    [Fact]
    public void LoadsLegacySampleData()
    {
        var dat = Path.Combine(AppContext.BaseDirectory, "..", "..", "..", "..", "..", "HS_WinFiller_VB", "Equ.dat");
        if (!File.Exists(dat)) return;
        var s = DataSheet.Load(dat);
        Assert.Equal(8, s.ColumnCount);
        Assert.Equal("Test1", s.Get(1, 0));
    }
}

public class VbTextTests
{
    [Theory]
    [InlineData("12abc", 12)]
    [InlineData("0.3", 0.3)]
    [InlineData("  -4.5x", -4.5)]
    [InlineData("abc", 0)]
    [InlineData("", 0)]
    [InlineData("1 000", 1000)]
    public void ValMatchesVb6(string s, double expected) => Assert.Equal(expected, VbText.Val(s));

    [Fact]
    public void MidIsOneBasedAndLenient()
    {
        Assert.Equal("bc", VbText.Mid("abc", 2));
        Assert.Equal("b", VbText.Mid("abc", 2, 1));
        Assert.Equal("", VbText.Mid("abc", 5));
        Assert.Equal("ab", VbText.Mid("ab", 1, 9));
    }
}

public class ScriptProgramTests
{
    [Fact]
    public void FindsIncludeAndLabels()
    {
        var p = new ScriptProgram("'INCLUDE C:\\daten.txt\r\nKa\r\n:Ziel\r\nKb\r\n");
        Assert.Equal("C:\\daten.txt", p.IncludeFile);
        Assert.Equal(4, p.Lines.Count);
        Assert.Equal(2, p.FindLabel("Ziel"));
        Assert.Equal(-1, p.FindLabel("Nix"));
    }
}
