using Wpf.Ui.Controls;

namespace HsWinFiller.App;

public partial class HelpWindow : FluentWindow
{
    public HelpWindow()
    {
        InitializeComponent();
        ShowText();
        // offenes Hilfefenster folgt einem Sprachwechsel
        Loc.Instance.PropertyChanged += OnLanguageChanged;
        Closed += (_, _) => Loc.Instance.PropertyChanged -= OnLanguageChanged;
    }

    private void OnLanguageChanged(object? sender, System.ComponentModel.PropertyChangedEventArgs e) => ShowText();

    private void ShowText() => Text.Text = HelpText.ScriptCommands;
}
