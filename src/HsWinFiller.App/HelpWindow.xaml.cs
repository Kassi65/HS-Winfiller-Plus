using Wpf.Ui.Controls;

namespace HsWinFiller.App;

public partial class HelpWindow : FluentWindow
{
    public HelpWindow()
    {
        InitializeComponent();
        Text.Text = HelpText.ScriptCommands;
    }
}
