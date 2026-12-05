using System.Text;

namespace HsWinFiller.Core;

/// <summary>
/// Wandelt aufgezeichnete Tastendrücke in Scriptzeilen um (Befehl <c>k</c>). Normale Zeichen werden
/// gesammelt; jede Sondertaste ({TAB}, {ENTER}, Pfeile, F-Tasten ...) und jede Strg-/Alt-Kombination
/// schließt die Zeile ab. Dreimal hintereinander Strg (ohne andere Taste dazwischen) beendet die Aufzeichnung.
/// </summary>
public sealed class KeyRecorder
{
    public const char Command = 'k';
    private const int VkCtrl = 0x11, VkLCtrl = 0xA2, VkRCtrl = 0xA3, VkPause = 0x13, VkX = 0x58;
    private const int CtrlPressesToFinish = 3;

    private readonly StringBuilder _buffer = new();
    private int _ctrlCount;

    /// <summary>Unfertige Zeile (inkl. Befehlsbuchstabe), "" wenn noch nichts gesammelt wurde.</summary>
    public string CurrentLine => _buffer.Length == 0 ? "" : Command + _buffer.ToString();

    public bool IsFinished { get; private set; }

    /// <summary>
    /// Kommentarzeile mit dem Titel des Fensters, in dem aufgezeichnet wird, z.B. "#F*Unbenannt – Editor".
    /// "#" wird beim Abspielen ignoriert; ohne "#" wird daraus ein F-Befehl (auf das Fenster warten).
    /// </summary>
    public static string WindowLine(string title) => "#F" + title;

    /// <summary>Die unfertige Zeile hat sich geändert (Argument wie <see cref="CurrentLine"/>).</summary>
    public event Action<string>? CurrentLineChanged;

    /// <summary>Eine Zeile ist fertig (inkl. Befehlsbuchstabe).</summary>
    public event Action<string>? LineCompleted;

    /// <summary>Dreimal Strg wurde gedrückt; die Aufzeichnung ist beendet.</summary>
    public event Action? Finished;

    /// <summary>Ein Tastendruck.</summary>
    /// <param name="virtualKey">Windows-VK-Code.</param>
    /// <param name="modifiers">Gedrückte Umschalttasten (AltGr = Strg+Alt).</param>
    /// <param name="text">Vom Tastaturlayout erzeugte Zeichen oder null.</param>
    public void KeyDown(int virtualKey, KeyModifiers modifiers, string? text)
    {
        if (IsFinished) return;

        if (virtualKey is VkCtrl or VkLCtrl or VkRCtrl)
        {
            if (++_ctrlCount >= CtrlPressesToFinish) Finish();
            return;
        }
        if (IsModifierOnly(virtualKey)) return;
        _ctrlCount = 0;

        bool ctrl = modifiers.HasFlag(KeyModifiers.Ctrl), alt = modifiers.HasFlag(KeyModifiers.Alt);
        if (virtualKey == VkPause || (virtualKey == VkX && ctrl && alt)) return;   // Not-Aus-Hotkeys

        // Zeichen (auch AltGr = Strg+Alt); nur Strg oder nur Alt ist ein Tastenkürzel
        if (!string.IsNullOrEmpty(text) && ctrl == alt && text.All(c => c >= ' ') && SendKeysParser.KeyName(virtualKey) == null)
        {
            foreach (var c in text) _buffer.Append(SendKeysParser.EscapeChar(c));
            CurrentLineChanged?.Invoke(CurrentLine);
            return;
        }

        string prefix = (modifiers.HasFlag(KeyModifiers.Shift) ? "+" : "") + (ctrl ? "^" : "") + (alt ? "%" : "");
        if (SendKeysParser.KeyName(virtualKey) is { } name)
        {
            CompleteLine(prefix + "{" + name + "}");
        }
        else if ((ctrl || alt) && virtualKey is >= 0x30 and <= 0x39 or >= 0x41 and <= 0x5A)
        {
            CompleteLine(prefix + char.ToLowerInvariant((char)virtualKey));
        }
        // alle anderen Tasten (Druck, Medientasten ...) werden nicht aufgenommen
    }

    private void CompleteLine(string suffix)
    {
        _buffer.Append(suffix);
        var line = CurrentLine;
        _buffer.Clear();
        LineCompleted?.Invoke(line);
        CurrentLineChanged?.Invoke("");
    }

    private void Finish()
    {
        if (_buffer.Length > 0) CompleteLine("");
        IsFinished = true;
        Finished?.Invoke();
    }

    /// <summary>Shift, Alt, Windows-Taste, Feststell-/Num-/Rollen-Taste (Strg wird gesondert gezählt).</summary>
    private static bool IsModifierOnly(int vk) =>
        vk is 0x10 or 0x12 or 0xA0 or 0xA1 or 0xA4 or 0xA5 or 0x5B or 0x5C or 0x14 or 0x90 or 0x91;
}
