using System.ComponentModel;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Data;
using System.Windows.Documents;
using System.Windows.Markup;
using HsWinFiller.Core;

namespace HsWinFiller.App;

/// <summary>Texte für die Bindungen der Oberfläche; <see cref="Refresh"/> wirkt beim Sprachwechsel sofort.</summary>
public sealed class Loc : INotifyPropertyChanged
{
    public static Loc Instance { get; } = new();

    public string this[string key] => Texte.T(key);

    public event PropertyChangedEventHandler? PropertyChanged;

    public void Refresh() => PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(Binding.IndexerName));
}

/// <summary>XAML: <c>Content="{local:T Schlüssel}"</c> – gebunden, folgt also der Sprache.</summary>
[MarkupExtensionReturnType(typeof(object))]
public sealed class TExtension(string key) : MarkupExtension
{
    public override object ProvideValue(IServiceProvider serviceProvider) =>
        new Binding($"[{key}]") { Source = Loc.Instance, Mode = BindingMode.OneWay }.ProvideValue(serviceProvider);
}

/// <summary>Text mit <c>**fett**</c>-Markierungen in einem TextBlock.</summary>
public static class Rich
{
    public static readonly DependencyProperty TextProperty = DependencyProperty.RegisterAttached(
        "Text", typeof(string), typeof(Rich), new PropertyMetadata("", OnTextChanged));

    public static string GetText(DependencyObject o) => (string)o.GetValue(TextProperty);
    public static void SetText(DependencyObject o, string value) => o.SetValue(TextProperty, value);

    private static void OnTextChanged(DependencyObject o, DependencyPropertyChangedEventArgs e)
    {
        if (o is not TextBlock block) return;
        block.Inlines.Clear();
        var parts = ((string)e.NewValue ?? "").Split("**");
        for (int i = 0; i < parts.Length; i++)
        {
            var run = new Run(parts[i]);
            block.Inlines.Add(i % 2 == 1 ? new Bold(run) : run);
        }
        block.ToolTip = string.Concat(parts);   // lange Texte werden gekürzt angezeigt
    }
}

/// <summary>Eintrag einer Auswahlliste, dessen Beschriftung der Sprache folgt.</summary>
public sealed class Choice(Func<string> label) : INotifyPropertyChanged
{
    public string Label => label();
    public event PropertyChangedEventHandler? PropertyChanged;
    public void Refresh() => PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(nameof(Label)));
    public override string ToString() => Label;
}
