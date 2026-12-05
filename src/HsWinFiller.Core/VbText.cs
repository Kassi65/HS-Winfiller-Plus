using System.Globalization;
using System.Text;

namespace HsWinFiller.Core;

/// <summary>Nachbildung der VB6-Textfunktionen, auf die die Scriptsyntax aufbaut.</summary>
public static class VbText
{
    /// <summary>Entspricht VB6 Mid(s, start) mit 1-basiertem start.</summary>
    public static string Mid(string s, int start) =>
        start > s.Length ? "" : s.Substring(Math.Max(start, 1) - 1);

    /// <summary>Entspricht VB6 Mid(s, start, length) mit 1-basiertem start.</summary>
    public static string Mid(string s, int start, int length)
    {
        if (start > s.Length) return "";
        int from = Math.Max(start, 1) - 1;
        return s.Substring(from, Math.Min(length, s.Length - from));
    }

    /// <summary>
    /// Entspricht VB6 Val: liest die führende Zahl (Punkt als Dezimaltrenner, Leerzeichen werden
    /// ignoriert), 0 wenn keine Zahl am Anfang steht.
    /// </summary>
    public static double Val(string? s)
    {
        if (string.IsNullOrEmpty(s)) return 0;
        var sb = new StringBuilder();
        bool seenDigit = false, seenDot = false, seenExp = false;
        int i = 0;
        while (i < s.Length && (s[i] == ' ' || s[i] == '\t')) i++;
        if (i < s.Length && (s[i] == '+' || s[i] == '-')) sb.Append(s[i++]);
        for (; i < s.Length; i++)
        {
            char c = s[i];
            if (c == ' ') continue;
            if (char.IsAsciiDigit(c)) { sb.Append(c); seenDigit = true; }
            else if (c == '.' && !seenDot && !seenExp) { sb.Append(c); seenDot = true; }
            else if ((c == 'e' || c == 'E' || c == 'd' || c == 'D') && seenDigit && !seenExp)
            {
                int j = i + 1;
                if (j < s.Length && (s[j] == '+' || s[j] == '-')) j++;
                if (j < s.Length && char.IsAsciiDigit(s[j]))
                {
                    seenExp = true;
                    sb.Append('E');
                    if (s[i + 1] is '+' or '-') sb.Append(s[++i]);
                }
                else break;
            }
            else break;
        }
        return seenDigit && double.TryParse(sb.ToString(), NumberStyles.Float, CultureInfo.InvariantCulture, out var d)
            ? d : 0;
    }

    public static int ValInt(string? s) => (int)Val(s);
}
