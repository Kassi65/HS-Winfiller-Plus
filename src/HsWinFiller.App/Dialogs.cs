using System.Windows;
using Microsoft.Win32;

namespace HsWinFiller.App;

public enum AskResult { Yes, No, Cancel }

public interface IDialogs
{
    string? OpenFile(string title, string filter);
    string? SaveFile(string title, string filter, string? fileName, string defaultExt);
    AskResult AskYesNoCancel(string text, string title);
    bool AskYesNo(string text, string title);
    void Info(string text, string title);
    void Error(string text, string title);
}

public sealed class Dialogs : IDialogs
{
    public string? OpenFile(string title, string filter)
    {
        var dlg = new OpenFileDialog { Title = title, Filter = filter };
        return dlg.ShowDialog() == true ? dlg.FileName : null;
    }

    public string? SaveFile(string title, string filter, string? fileName, string defaultExt)
    {
        var dlg = new SaveFileDialog { Title = title, Filter = filter, DefaultExt = defaultExt, FileName = fileName ?? "" };
        return dlg.ShowDialog() == true ? dlg.FileName : null;
    }

    public AskResult AskYesNoCancel(string text, string title) =>
        Show(text, title, MessageBoxButton.YesNoCancel, MessageBoxImage.Question) switch
        {
            MessageBoxResult.Yes => AskResult.Yes,
            MessageBoxResult.No => AskResult.No,
            _ => AskResult.Cancel,
        };

    public bool AskYesNo(string text, string title) =>
        Show(text, title, MessageBoxButton.YesNo, MessageBoxImage.Question) == MessageBoxResult.Yes;

    public void Info(string text, string title) =>
        Show(text, title, MessageBoxButton.OK, MessageBoxImage.Information);

    public void Error(string text, string title) =>
        Show(text, title, MessageBoxButton.OK, MessageBoxImage.Error);

    /// <summary>
    /// Meldung zum Hauptfenster; ist ein anderes Programm (z.B. das Zielprogramm) im Vordergrund, wird das Hauptfenster
    /// kurz nach vorn geholt, damit die Meldung nicht unsichtbar dahinter aufgeht.
    /// </summary>
    private static MessageBoxResult Show(string text, string title, MessageBoxButton buttons, MessageBoxImage image)
    {
        var owner = Application.Current?.MainWindow;
        if (owner is not { IsLoaded: true }) return MessageBox.Show(text, title, buttons, image);

        bool wasTopmost = owner.Topmost;
        if (!owner.IsActive)
        {
            if (owner.WindowState == WindowState.Minimized) owner.WindowState = WindowState.Normal;
            owner.SetCurrentValue(Window.TopmostProperty, true);   // SetCurrentValue erhält die Bindung an "immer im Vordergrund"
            owner.Activate();
        }
        try
        {
            return MessageBox.Show(owner, text, title, buttons, image);
        }
        finally
        {
            owner.SetCurrentValue(Window.TopmostProperty, wasTopmost);
        }
    }
}
