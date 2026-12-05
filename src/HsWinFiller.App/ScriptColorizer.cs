using System.Windows;
using System.Windows.Media;
using ICSharpCode.AvalonEdit.Document;
using ICSharpCode.AvalonEdit.Rendering;

namespace HsWinFiller.App;

/// <summary>Färbt den Befehlsbuchstaben jeder Scriptzeile nach Befehlsgruppe ein.</summary>
internal sealed class ScriptColorizer : DocumentColorizingTransformer
{
    private static Brush B(byte r, byte g, byte b)
    {
        var br = new SolidColorBrush(Color.FromRgb(r, g, b));
        br.Freeze();
        return br;
    }

    private static readonly (Brush Comment, Brush Label, Brush Keys, Brush Cond, Brush Window, Brush Flow) Light =
        (B(0x6A, 0x99, 0x55), B(0x80, 0x3D, 0xA8), B(0x00, 0x5A, 0xB4), B(0xC0, 0x62, 0x00), B(0x00, 0x7A, 0x72), B(0xC4, 0x1F, 0x1F));

    private static readonly (Brush Comment, Brush Label, Brush Keys, Brush Cond, Brush Window, Brush Flow) Dark =
        (B(0x7C, 0xB3, 0x6B), B(0xC5, 0x86, 0xE0), B(0x6C, 0xB6, 0xFF), B(0xFF, 0xA7, 0x4D), B(0x4E, 0xD8, 0xC8), B(0xFF, 0x6B, 0x6B));

    protected override void ColorizeLine(DocumentLine line)
    {
        if (line.Length == 0) return;
        char c = CurrentContext.Document.GetCharAt(line.Offset);
        var p = ThemeHelper.IsDark ? Dark : Light;

        switch (c)
        {
            case '\'':
            case '#':   // z.B. "#F<Fenstertitel>" aus der Aufzeichnung
                ChangeLinePart(line.Offset, line.EndOffset, e =>
                {
                    e.TextRunProperties.SetForegroundBrush(p.Comment);
                    e.TextRunProperties.SetTypeface(new Typeface(e.TextRunProperties.Typeface.FontFamily,
                        FontStyles.Italic, FontWeights.Normal, FontStretches.Normal));
                });
                return;
            case ':':
                ChangeLinePart(line.Offset, line.EndOffset, e => e.TextRunProperties.SetForegroundBrush(p.Label));
                return;
        }

        Brush? brush = c switch
        {
            'K' or 'k' or 'S' or 's' or 'A' or 'V' or 'D' or 'J' or 'Q' => p.Keys,
            'x' or 'X' or 'q' or 'y' or 'Y' => p.Cond,
            'W' or 'w' or 'F' or 'f' or 'C' or 'c' or 'R' or 'P' or 'p' or 'M' or 'm' => p.Window,
            'G' or 'Z' or 'N' or 'H' or 'h' => p.Flow,
            _ => null,
        };
        if (brush == null) return;
        ChangeLinePart(line.Offset, line.Offset + 1, e =>
        {
            e.TextRunProperties.SetForegroundBrush(brush);
            e.TextRunProperties.SetTypeface(new Typeface(e.TextRunProperties.Typeface.FontFamily,
                FontStyles.Normal, FontWeights.Bold, FontStretches.Normal));
        });
    }
}
