using HsWinFiller.Core;

namespace HsWinFiller.Tests;

public class SendKeysParserTests
{
    [Fact]
    public void PlainTextAndNamedKeys()
    {
        var k = SendKeysParser.Parse("a{TAB}{ENTER}");
        Assert.Equal(3, k.Count);
        Assert.Equal('a', k[0].Char);
        Assert.Equal(0x09, k[1].VirtualKey);
        Assert.Equal(0x0D, k[2].VirtualKey);
    }

    [Fact]
    public void ModifiersApplyToNextKeyOrGroup()
    {
        var k = SendKeysParser.Parse("^a%(ef)+{F8}");
        Assert.Equal((KeyModifiers.Ctrl, 'a'), (k[0].Modifiers, k[0].Char!.Value));
        Assert.Equal(KeyModifiers.Alt, k[1].Modifiers);
        Assert.Equal(KeyModifiers.Alt, k[2].Modifiers);
        Assert.Equal(KeyModifiers.Shift, k[3].Modifiers);
        Assert.Equal(0x77, k[3].VirtualKey);   // F8
    }

    [Theory]
    [InlineData("{+}", '+')]
    [InlineData("{^}", '^')]
    [InlineData("{%}", '%')]
    [InlineData("{{}", '{')]
    [InlineData("{}}", '}')]
    [InlineData("{(}", '(')]
    public void BracedSpecialCharacters(string input, char expected)
    {
        var k = SendKeysParser.Parse(input);
        Assert.Single(k);
        Assert.Equal(expected, k[0].Char);
        Assert.Equal(KeyModifiers.None, k[0].Modifiers);
    }

    [Fact]
    public void RepeatCount()
    {
        Assert.Equal(3, SendKeysParser.Parse("{LEFT 3}").Count);
    }

    [Fact]
    public void TildeIsEnter() => Assert.Equal(0x0D, SendKeysParser.Parse("~")[0].VirtualKey);

    [Fact]
    public void UnknownNameIsSentLiterally() =>
        Assert.Equal("{XY}", string.Concat(SendKeysParser.Parse("{XY}").Select(s => s.Char)));
}
