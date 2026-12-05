namespace HsWinFiller.Core;

/// <summary>Eine Scriptzeile: das erste Zeichen ist der Befehl (case-sensitiv), der Rest das Argument.</summary>
public readonly record struct ScriptLine(string Raw)
{
    public char Code => Raw.Length > 0 ? Raw[0] : '\0';
    public string Arg => Raw.Length > 1 ? Raw[1..] : "";
}

/// <summary>Geladenes Befehlsscript (.fil).</summary>
public sealed class ScriptProgram
{
    private readonly Dictionary<string, int> _labels = new(StringComparer.Ordinal);

    public IReadOnlyList<ScriptLine> Lines { get; }

    /// <summary>Datendatei aus einer Zeile <c>'INCLUDE &lt;Datei&gt;</c>, sonst null.</summary>
    public string? IncludeFile { get; }

    public ScriptProgram(string text)
    {
        var raw = text.Split(["\r\n", "\n", "\r"], StringSplitOptions.None);
        // ein abschließender Zeilenumbruch erzeugt keine zusätzliche Scriptzeile
        int count = raw.Length > 0 && raw[^1] == "" ? raw.Length - 1 : raw.Length;
        var lines = new List<ScriptLine>(count);
        for (int i = 0; i < count; i++)
        {
            lines.Add(new ScriptLine(raw[i]));
            if (raw[i].StartsWith("'INCLUDE", StringComparison.Ordinal))
                IncludeFile = raw[i][8..].Trim();
            else if (raw[i].StartsWith(':'))
                _labels.TryAdd(raw[i].TrimEnd(), i);
        }
        Lines = lines;
    }

    /// <summary>
    /// Vollständiger Pfad der <c>'INCLUDE</c>-Datei. Relative Pfade gelten ab dem Ordner des Scripts;
    /// gibt es die Datei dort nicht, wie bisher ab dem aktuellen Verzeichnis.
    /// </summary>
    public static string ResolveInclude(string scriptPath, string include)
    {
        if (Path.IsPathRooted(include)) return include;
        var dir = Path.GetDirectoryName(Path.GetFullPath(scriptPath)) ?? "";
        var besideScript = Path.GetFullPath(Path.Combine(dir, include));
        return File.Exists(besideScript) || !File.Exists(include) ? besideScript : Path.GetFullPath(include);
    }

    public static ScriptProgram Load(string path) =>
        new(File.ReadAllText(path, FileEncoding.Ansi));

    /// <summary>Zeilenindex der Marke (z.B. "Ziel1" für ":Ziel1") oder -1.</summary>
    public int FindLabel(string name) =>
        _labels.TryGetValue((":" + name).TrimEnd(), out var i) ? i : -1;
}
