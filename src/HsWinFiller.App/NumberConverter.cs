using System.Globalization;
using System.Windows.Data;
using HsWinFiller.Core;

namespace HsWinFiller.App;

/// <summary>
/// Zahlenfelder wie im Original: Anzeige mit Punkt (0.3), Eingabe mit Punkt oder Komma.
/// </summary>
internal sealed class NumberConverter : IValueConverter
{
    public static NumberConverter Instance { get; } = new();

    public object Convert(object value, Type targetType, object parameter, CultureInfo culture) =>
        System.Convert.ToString(value, CultureInfo.InvariantCulture) ?? "";

    public object ConvertBack(object value, Type targetType, object parameter, CultureInfo culture)
    {
        double d = VbText.Val((value as string ?? "").Replace(',', '.'));
        return targetType == typeof(int) ? (int)Math.Max(d, 0) : Math.Max(d, 0);
    }
}
