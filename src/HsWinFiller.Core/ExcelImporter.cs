using System.Globalization;
using ExcelDataReader;

namespace HsWinFiller.Core;

/// <summary>Importiert das erste Tabellenblatt einer Excel-Datei (.xls und .xlsx) als <see cref="DataSheet"/>.</summary>
public static class ExcelImporter
{
    public static DataSheet Load(string path)
    {
        _ = FileEncoding.Ansi;   // registriert die Codepages, die ExcelDataReader für .xls braucht
        using var stream = new FileStream(path, FileMode.Open, FileAccess.Read, FileShare.ReadWrite);
        using var reader = ExcelReaderFactory.CreateReader(stream);

        var rows = new List<string[]>();
        int cols = 0;
        while (reader.Read())
        {
            var row = new string[reader.FieldCount];
            for (int i = 0; i < row.Length; i++) row[i] = Format(reader.GetValue(i));
            cols = Math.Max(cols, row.Length);
            if (row.All(c => c == "")) continue;   // Leerzeilen raus
            rows.Add(row);
        }
        return DataSheet.FromRows(cols, rows);
    }

    private static string Format(object? v) => v switch
    {
        null => "",
        DateTime d => d.TimeOfDay == TimeSpan.Zero ? d.ToString("d", CultureInfo.CurrentCulture) : d.ToString("g", CultureInfo.CurrentCulture),
        double n => n.ToString("G15", CultureInfo.CurrentCulture),
        bool b => b ? "WAHR" : "FALSCH",
        _ => Convert.ToString(v, CultureInfo.CurrentCulture) ?? "",
    };
}
