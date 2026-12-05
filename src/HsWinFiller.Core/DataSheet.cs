using System.Text;

namespace HsWinFiller.Core;

/// <summary>Zeichenkodierung der Alt-Dateien (.fil/.dat/.txt): Windows-1252.</summary>
public static class FileEncoding
{
    public static Encoding Ansi { get; } = CreateAnsi();

    private static Encoding CreateAnsi()
    {
        Encoding.RegisterProvider(CodePagesEncodingProvider.Instance);
        return Encoding.GetEncoding(1252);
    }
}

/// <summary>
/// Datentabelle. Zeile 0 enthält die Spaltennummern (0..n-1), die Daten beginnen in Zeile 1,
/// Spalten sind 0-basiert - wie im MSFlexGrid des VB6-Originals.
/// </summary>
public sealed class DataSheet
{
    private readonly List<string[]> _rows = [];

    public int ColumnCount { get; private set; }

    /// <summary>Anzahl Zeilen inkl. Kopfzeile.</summary>
    public int RowCount => _rows.Count;

    public static DataSheet Empty() => FromRows(0, []);

    public static DataSheet FromRows(int columnCount, IEnumerable<string[]> dataRows)
    {
        var sheet = new DataSheet { ColumnCount = columnCount };
        sheet._rows.Add(Enumerable.Range(0, columnCount).Select(i => i.ToString()).ToArray());
        foreach (var r in dataRows) sheet._rows.Add(Normalize(r, columnCount));
        return sheet;
    }

    /// <summary>Liest eine Tab-getrennte Datei. Leerzeilen und reine Tab-Zeilen werden ausgelassen.</summary>
    public static DataSheet Load(string path) => Parse(File.ReadAllText(path, FileEncoding.Ansi));

    public static DataSheet Parse(string text)
    {
        var lines = text.Split(["\r\n", "\n", "\r"], StringSplitOptions.None);
        int first = Array.FindIndex(lines, l => l.Trim() != "");
        if (first < 0) return Empty();

        // Spaltenzahl richtet sich nach der ersten nicht leeren Zeile
        int cols = lines[first].Count(c => c == '\t') + 1;
        var onlyTabs = new string('\t', cols - 1);
        var data = new List<string[]>();
        for (int i = first; i < lines.Length; i++)
        {
            var line = lines[i];
            if (line.Trim() == "" || line == onlyTabs) continue;
            data.Add(line.Split('\t'));
        }
        return FromRows(cols, data);
    }

    public string Get(int row, int col) =>
        row >= 0 && row < _rows.Count && col >= 0 && col < ColumnCount ? _rows[row][col] : "";

    public void Set(int row, int col, string value)
    {
        if (row < 1 || row >= _rows.Count || col < 0 || col >= ColumnCount) return;
        _rows[row][col] = value;
    }

    public IReadOnlyList<string[]> DataRows => _rows.Skip(1).ToList();

    /// <summary>
    /// Schreibt die Datenzeilen Tab-getrennt (CP1252, CRLF). Anders als in VB6 ohne abschließenden
    /// Tab, damit sich beim erneuten Laden die Spaltenzahl nicht erhöht.
    /// </summary>
    public void Save(string path)
    {
        var sb = new StringBuilder();
        for (int r = 1; r < _rows.Count; r++)
            sb.Append(string.Join('\t', _rows[r])).Append("\r\n");
        File.WriteAllText(path, sb.ToString(), FileEncoding.Ansi);
    }

    private static string[] Normalize(string[] row, int cols)
    {
        var result = new string[cols];
        for (int i = 0; i < cols; i++) result[i] = i < row.Length ? row[i] : "";
        return result;
    }
}
