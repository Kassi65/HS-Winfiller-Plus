using System.Globalization;
using ExcelDataReader;

namespace HsWinFiller.Core;

/// <summary>Importiert das erste Tabellenblatt einer Excel-Datei (.xls und .xlsx) als <see cref="DataSheet"/>.</summary>
public static class ExcelImporter
{
    /// <summary>
    /// Format für Zahlen, Datumsangaben und Wahrheitswerte der importierten Zellen: die Windows-Region,
    /// nicht die Programmsprache – die Werte werden in andere Programme getippt. Wird beim Start gesetzt.
    /// </summary>
    public static CultureInfo? Culture { get; set; }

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

    private static string Format(object? v)
    {
        var culture = Culture ?? CultureInfo.CurrentCulture;
        return v switch
        {
            null => "",
            DateTime d => d.ToString(d.TimeOfDay == TimeSpan.Zero ? "d" : "g", culture),
            double n => n.ToString("G15", culture),
            bool b => Truth(b, culture),
            _ => Convert.ToString(v, culture) ?? "",
        };
    }

    /// <summary>Wahrheitswert so, wie ihn Excel in dieser Region anzeigt.</summary>
    private static string Truth(bool b, CultureInfo culture) => culture.TwoLetterISOLanguageName switch
    {
        "de" => b ? "WAHR" : "FALSCH",
        "es" => b ? "VERDADERO" : "FALSO",
        "fr" => b ? "VRAI" : "FAUX",
        _ => b ? "TRUE" : "FALSE",
    };
}
