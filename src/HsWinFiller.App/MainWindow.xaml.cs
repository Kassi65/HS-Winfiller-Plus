using System.Collections.Specialized;
using System.ComponentModel;
using System.Globalization;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Data;
using System.Windows.Input;
using System.Windows.Interop;
using System.Windows.Threading;
using ICSharpCode.AvalonEdit.Rendering;
using HsWinFiller.Windows;
using static HsWinFiller.Core.Texte;
using Wpf.Ui.Controls;

namespace HsWinFiller.App;

internal sealed class BoolToVisibility : IValueConverter
{
    public static BoolToVisibility Instance { get; } = new();

    public object Convert(object value, Type targetType, object parameter, CultureInfo culture) =>
        value is true ? Visibility.Visible : Visibility.Collapsed;

    public object ConvertBack(object value, Type targetType, object parameter, CultureInfo culture) =>
        throw new NotSupportedException();
}

public partial class MainWindow : FluentWindow
{
    private const int HotkeyPause = 1, HotkeyCtrlAltX = 2, WmHotkey = 0x0312;
    private const uint ModAlt = 1, ModControl = 2, ModNoRepeat = 0x4000;

    private readonly MainViewModel _vm;
    private readonly CurrentLineHighlighter _lineHighlighter = new();
    private readonly DispatcherTimer _mouseTimer;
    private bool _syncingEditor, _syncingGrid;

    public MainWindow()
    {
        _vm = new MainViewModel(new Dialogs());
        DataContext = _vm;
        InitializeComponent();

        ThemeBox.ItemsSource = _vm.ThemeChoices;
        _vm.LanguageChanged += () =>
        {
            BuildKeyPalette();
            Editor.TextArea.TextView.Redraw();
        };
        AppLogo.Source = LoadLargestIconFrame();
        Editor.TextArea.TextView.LineTransformers.Add(new ScriptColorizer());
        Editor.TextArea.TextView.BackgroundRenderers.Add(_lineHighlighter);
        InputBindings.Add(new KeyBinding(new ActionCommand(Close), Key.B, ModifierKeys.Alt));

        // Mausposition live anzeigen
        _mouseTimer = new DispatcherTimer { Interval = TimeSpan.FromMilliseconds(150) };
        _mouseTimer.Tick += (_, _) => _vm.UpdateLiveMouse();
        _mouseTimer.Start();
        Editor.TextChanged += (_, _) =>
        {
            if (_syncingEditor) return;
            _syncingEditor = true;
            _vm.ScriptText = Editor.Text;
            _syncingEditor = false;
        };
        BuildKeyPalette();

        _vm.PropertyChanged += OnViewModelChanged;
        _vm.RecordingStarted += OnRecordingStarted;
        _vm.RecordingLineChanged += SetRecordLineText;
        _vm.RecordingLineCompleted += OnRecordingLineCompleted;
        _vm.RecordingEnded += OnRecordingEnded;
        ((INotifyCollectionChanged)_vm.Log).CollectionChanged += (_, _) =>
        {
            if (LogList.Items.Count > 0) LogList.ScrollIntoView(LogList.Items[^1]);
        };

        ThemeHelper.Apply(_vm.ThemeName);
        _vm.Startup(App.ScriptArgument);
        Loaded += (_, _) => SelectGridRow();
        Closing += OnClosing;
    }

    // ---- Notaus-Hotkeys -------------------------------------------------------------------

    protected override void OnSourceInitialized(EventArgs e)
    {
        base.OnSourceInitialized(e);
        var hwnd = new WindowInteropHelper(this).Handle;
        HwndSource.FromHwnd(hwnd)?.AddHook(WndProc);
        // Pause-Taste und Strg+Alt+X stoppen auch, wenn eine andere Anwendung im Vordergrund ist
        NativeHotkeys.Register(hwnd, HotkeyPause, ModNoRepeat, 0x13);
        NativeHotkeys.Register(hwnd, HotkeyCtrlAltX, ModControl | ModAlt | ModNoRepeat, 0x58);
    }

    protected override void OnClosed(EventArgs e)
    {
        _mouseTimer.Stop();
        var hwnd = new WindowInteropHelper(this).Handle;
        NativeHotkeys.Unregister(hwnd, HotkeyPause);
        NativeHotkeys.Unregister(hwnd, HotkeyCtrlAltX);
        base.OnClosed(e);
    }

    private nint WndProc(nint hwnd, int msg, nint wParam, nint lParam, ref bool handled)
    {
        if (msg == WmHotkey)
        {
            _vm.Stop();
            handled = true;
        }
        return 0;
    }

    // ---- ViewModel <-> Oberfläche ---------------------------------------------------------

    private void OnViewModelChanged(object? sender, PropertyChangedEventArgs e)
    {
        switch (e.PropertyName)
        {
            case nameof(MainViewModel.ScriptText) when !_syncingEditor:
                _syncingEditor = true;
                if (Editor.Text != _vm.ScriptText) Editor.Text = _vm.ScriptText;
                _syncingEditor = false;
                break;
            case nameof(MainViewModel.Row):
            case nameof(MainViewModel.Table):
                SelectGridRow();
                break;
            case nameof(MainViewModel.ExecutingLine):
                _lineHighlighter.Line = _vm.ExecutingLine;
                if (_vm.ExecutingLine > 0 && _vm.ExecutingLine <= Editor.Document.LineCount)
                    Editor.ScrollToLine(_vm.ExecutingLine);
                Editor.TextArea.TextView.InvalidateLayer(KnownLayer.Background);
                break;
            case nameof(MainViewModel.ThemeName):
                ThemeHelper.Apply(_vm.ThemeName);
                Editor.TextArea.TextView.Redraw();
                break;
        }
    }

    private void SelectGridRow()
    {
        if (Grid.Items.Count == 0) return;
        int index = Math.Clamp(_vm.Row - 1, 0, Grid.Items.Count - 1);
        _syncingGrid = true;
        try
        {
            Grid.SelectedIndex = index;
            Grid.ScrollIntoView(Grid.Items[index]);
        }
        finally { _syncingGrid = false; }
    }

    private void OnClosing(object? sender, CancelEventArgs e)
    {
        _vm.Stop();
        if (!_vm.ConfirmClose()) e.Cancel = true;
    }

    private void OnHelp(object sender, RoutedEventArgs e) => new HelpWindow { Owner = this }.Show();

    private void OnExit(object sender, RoutedEventArgs e) => Close();

    /// <summary>Sprachmenü unter der Weltkugel; die aktuelle Wahl ist angehakt.</summary>
    private void OnLanguage(object sender, RoutedEventArgs e)
    {
        var menu = new ContextMenu { PlacementTarget = (UIElement)sender, Placement = System.Windows.Controls.Primitives.PlacementMode.Bottom };
        for (int i = 0; i < _vm.LanguageChoices.Count; i++)
        {
            int index = i;
            var item = new System.Windows.Controls.MenuItem { Header = _vm.LanguageChoices[i].Label, IsCheckable = true, IsChecked = i == _vm.LanguageIndex };
            item.Click += (_, _) => _vm.LanguageIndex = index;
            menu.Items.Add(item);
        }
        menu.IsOpen = true;
    }

    /// <summary>Größte Auflösung aus app.ico (ein Image zeigt sonst nur das erste, kleinste Bild).</summary>
    private static System.Windows.Media.ImageSource LoadLargestIconFrame()
    {
        var stream = Application.GetResourceStream(new Uri("pack://application:,,,/app.ico")).Stream;
        var decoder = new System.Windows.Media.Imaging.IconBitmapDecoder(stream,
            System.Windows.Media.Imaging.BitmapCreateOptions.None, System.Windows.Media.Imaging.BitmapCacheOption.OnLoad);
        return decoder.Frames.OrderByDescending(f => f.PixelWidth).First();
    }

    // ---- Tabelle --------------------------------------------------------------------------

    private void OnAutoGeneratingColumn(object? sender, DataGridAutoGeneratingColumnEventArgs e)
    {
        // Spaltenköpfe sind die 0-basierten Spaltennummern, wie im Original
        e.Column.Header = e.PropertyName.TrimStart('C');
        e.Column.MinWidth = 60;
    }

    private void OnLoadingRow(object? sender, DataGridRowEventArgs e) =>
        e.Row.Header = (e.Row.GetIndex() + 1).ToString();

    private void OnCellEditEnding(object? sender, DataGridCellEditEndingEventArgs e)
    {
        if (e.EditAction != DataGridEditAction.Commit || e.EditingElement is not System.Windows.Controls.TextBox tb) return;
        if (!int.TryParse(e.Column.Header?.ToString(), out int col)) return;
        _vm.CellEdited(e.Row.GetIndex() + 1, col, tb.Text);
    }

    private void OnGridSelectionChanged(object sender, SelectionChangedEventArgs e)
    {
        if (_syncingGrid || Grid.SelectedIndex < 0) return;
        _vm.UserSelected(Grid.SelectedIndex + 1, _vm.Col);
    }

    private void OnGridCurrentCellChanged(object? sender, EventArgs e)
    {
        if (_syncingGrid || Grid.SelectedIndex < 0) return;
        if (int.TryParse(Grid.CurrentColumn?.Header?.ToString(), out int col))
            _vm.UserSelected(Grid.SelectedIndex + 1, col);
    }

    private void OnGoToKeyDown(object sender, System.Windows.Input.KeyEventArgs e)
    {
        if (e.Key != Key.Enter) return;
        _vm.GoToRow(GoToBox.Text);
        GoToBox.Clear();
    }

    // ---- Aufzeichnung ---------------------------------------------------------------------

    private int _recordLine;          // 1-basierte Zeile, in die gerade aufgezeichnet wird (0 = keine)
    private bool _recordLineOwned;    // Zeile wurde von der Aufzeichnung angelegt (darf am Ende entfernt werden)

    /// <summary>Aufzeichnung beginnt: in die Cursorzeile, wenn sie leer ist, sonst in eine neue Zeile dahinter.</summary>
    private void OnRecordingStarted()
    {
        var doc = Editor.Document;
        var line = doc.GetLineByOffset(Editor.CaretOffset);
        _recordLineOwned = line.Length > 0;
        if (_recordLineOwned)
        {
            doc.Insert(line.EndOffset, "\r\n");
            line = line.NextLine!;
        }
        _recordLine = line.LineNumber;
        Editor.IsReadOnly = true;
        ShowRecordLine();
    }

    private void SetRecordLineText(string text)
    {
        if (_recordLine == 0) return;
        var line = Editor.Document.GetLineByNumber(_recordLine);
        Editor.Document.Replace(line.Offset, line.Length, text);
    }

    private void OnRecordingLineCompleted(string text)
    {
        if (_recordLine == 0) return;
        SetRecordLineText(text);
        var line = Editor.Document.GetLineByNumber(_recordLine);
        Editor.Document.Insert(line.EndOffset, "\r\n");
        _recordLine++;
        _recordLineOwned = true;
        ShowRecordLine();
    }

    private void OnRecordingEnded()
    {
        if (_recordLine != 0)
        {
            var doc = Editor.Document;
            var line = doc.GetLineByNumber(_recordLine);
            int caret = line.EndOffset;
            if (line.Length == 0 && _recordLineOwned)
            {
                // leere Restzeile samt Zeilenumbruch davor entfernen
                if (line.PreviousLine is { } prev)
                {
                    doc.Remove(prev.EndOffset, line.EndOffset - prev.EndOffset);
                    caret = prev.EndOffset;
                }
                else if (line.NextLine is { } next)
                {
                    doc.Remove(line.Offset, next.Offset - line.Offset);
                    caret = line.Offset;
                }
            }
            Editor.CaretOffset = Math.Min(caret, doc.TextLength);
            _recordLine = 0;
        }
        Editor.IsReadOnly = false;
        _lineHighlighter.Line = 0;
        Editor.TextArea.TextView.InvalidateLayer(KnownLayer.Background);
    }

    private void ShowRecordLine()
    {
        _lineHighlighter.Line = _recordLine;
        Editor.ScrollToLine(_recordLine);
        Editor.TextArea.TextView.InvalidateLayer(KnownLayer.Background);
    }

    // ---- Tasten-Palette und Maus ----------------------------------------------------------

    private void BuildKeyPalette()
    {
        // Beschriftung und eingefügter Code wie im Original, ergänzt um weitere Funktionstasten
        (string Label, string Code, bool Modifier)[] keys =
        [
            (T("Taste_Enter"), "{ENTER}", false), (T("Taste_Tab"), "{TAB}", false), (T("Taste_Pos1"), "{HOME}", false), (T("Taste_Ende"), "{END}", false),
            (T("Taste_BildAuf"), "{PGUP}", false), (T("Taste_BildAb"), "{PGDN}", false), (T("Taste_Links"), "{LEFT}", false), (T("Taste_Rechts"), "{RIGHT}", false),
            (T("Taste_Hoch"), "{UP}", false), (T("Taste_Runter"), "{DOWN}", false), (T("Taste_Einfg"), "{INSERT}", false), (T("Taste_Entf"), "{DEL}", false),
            (T("Taste_Esc"), "{ESC}", false), (T("Taste_Rueck"), "{BS}", false),
            ("F1", "{F1}", false), ("F2", "{F2}", false), ("F3", "{F3}", false), ("F4", "{F4}", false), ("F5", "{F5}", false),
            ("F6", "{F6}", false), ("F7", "{F7}", false), ("F8", "{F8}", false), ("F9", "{F9}", false), ("F10", "{F10}", false),
            ("F11", "{F11}", false), ("F12", "{F12}", false),
            ("+", "{+}", false), ("%", "{%}", false), ("^", "{^}", false), ("~", "{~}", false), ("{", "{{}", false), ("}", "{}}", false),
            (T("Taste_Shift"), "+", true), (T("Taste_Strg"), "^", true), (T("Taste_Alt"), "%", true),
        ];
        KeyPalette.Children.Clear();
        foreach (var (label, code, modifier) in keys)
        {
            var b = new Wpf.Ui.Controls.Button
            {
                Content = label,
                Margin = new Thickness(0, 0, 4, 4),
                MinWidth = 48,
                Padding = new Thickness(8, 3, 8, 3),
                ToolTip = modifier ? F("Tip_Umschalttaste", code, label) : code,
                Appearance = modifier ? ControlAppearance.Caution : ControlAppearance.Secondary,
                Focusable = false,
            };
            b.Click += (_, _) => InsertIntoEditor(code);
            KeyPalette.Children.Add(b);
        }
    }

    private void InsertIntoEditor(string text)
    {
        Editor.Document.Insert(Editor.CaretOffset, text);
        Editor.Focus();
    }

    private bool HasMousePos => _vm.MousePosText.Length > 0 && char.IsAsciiDigit(_vm.MousePosText[0]);

    /// <summary>Doppelklick auf die gemerkte Position fügt "xxxx/yyyy" ein (wie im Original).</summary>
    private void OnMousePosClick(object sender, MouseButtonEventArgs e)
    {
        if (e.ClickCount == 2 && HasMousePos) InsertIntoEditor(_vm.MousePosText);
    }

    /// <summary>Fügt "Mxxxx/yyyy" als eigene Scriptzeile hinter der aktuellen Zeile ein.</summary>
    private void OnInsertMouseCommand(object sender, RoutedEventArgs e)
    {
        if (!HasMousePos) return;
        var line = Editor.Document.GetLineByOffset(Editor.CaretOffset);
        bool empty = line.Length == 0;
        int at = empty ? line.Offset : line.EndOffset;
        string text = (empty ? "" : "\r\n") + "M" + _vm.MousePosText;
        Editor.Document.Insert(at, text);
        Editor.CaretOffset = at + text.Length;
        Editor.Focus();
    }
}

internal sealed class ActionCommand(Action action) : ICommand
{
    public event EventHandler? CanExecuteChanged { add { } remove { } }
    public bool CanExecute(object? parameter) => true;
    public void Execute(object? parameter) => action();
}

internal static class NativeHotkeys
{
    [System.Runtime.InteropServices.DllImport("user32.dll")] private static extern bool RegisterHotKey(nint hWnd, int id, uint mods, uint vk);
    [System.Runtime.InteropServices.DllImport("user32.dll")] private static extern bool UnregisterHotKey(nint hWnd, int id);

    public static void Register(nint hwnd, int id, uint mods, uint vk) => RegisterHotKey(hwnd, id, mods, vk);
    public static void Unregister(nint hwnd, int id) => UnregisterHotKey(hwnd, id);
}
