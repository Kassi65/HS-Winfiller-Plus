using HsWinFiller.Core;

namespace HsWinFiller.Tests;

public class IncludePathTests
{
    [Fact]
    public void RelativeIncludeIsResolvedBesideScript()
    {
        var root = Directory.CreateTempSubdirectory("hswf-").FullName;
        try
        {
            Directory.CreateDirectory(Path.Combine(root, "tools"));
            Directory.CreateDirectory(Path.Combine(root, "daten"));
            var data = Path.Combine(root, "daten", "equ.dat");
            File.WriteAllText(data, "");
            var script = Path.Combine(root, "tools", "test.fil");

            Assert.Equal(data, ScriptProgram.ResolveInclude(script, @"..\daten\equ.dat"));
            Assert.Equal(data, ScriptProgram.ResolveInclude(script, data));   // absolut bleibt absolut
        }
        finally
        {
            Directory.Delete(root, recursive: true);
        }
    }

    [Fact]
    public void IncludeLineIsRead()
    {
        var p = new ScriptProgram("'INCLUDE ..\\daten\\equ.dat\r\nK{TAB}\r\n");
        Assert.Equal(@"..\daten\equ.dat", p.IncludeFile);
    }
}
