using System.Windows;
using System.Windows.Media;
using ICSharpCode.AvalonEdit.Rendering;

namespace HsWinFiller.App;

/// <summary>Hinterlegt während der Ausführung die gerade abgearbeitete Scriptzeile.</summary>
internal sealed class CurrentLineHighlighter : IBackgroundRenderer
{
    private static readonly Brush Fill = Freeze(new SolidColorBrush(Color.FromArgb(0x55, 0xFF, 0xC4, 0x00)));
    private static readonly Pen Border = Freeze(new Pen(Freeze(new SolidColorBrush(Color.FromArgb(0xB0, 0xFF, 0x9F, 0x00))), 1));

    /// <summary>1-basierte Zeilennummer, 0 = keine Markierung.</summary>
    public int Line { get; set; }

    public KnownLayer Layer => KnownLayer.Background;

    public void Draw(TextView textView, DrawingContext dc)
    {
        if (Line < 1) return;
        foreach (var visual in textView.VisualLines)
        {
            if (visual.FirstDocumentLine.LineNumber != Line) continue;
            double top = visual.VisualTop - textView.ScrollOffset.Y;
            dc.DrawRectangle(Fill, Border, new Rect(0, top, textView.ActualWidth, visual.Height));
            return;
        }
    }

    private static T Freeze<T>(T f) where T : Freezable
    {
        f.Freeze();
        return f;
    }
}
