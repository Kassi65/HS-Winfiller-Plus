using System.Runtime.InteropServices;
using System.Text;
using HsWinFiller.Core;
using static HsWinFiller.Windows.NativeMethods;

namespace HsWinFiller.Windows;

/// <summary>
/// Globaler Tastatur-Hook für die Aufzeichnung. Meldet Tastendrücke in anderen Anwendungen mit
/// Umschalttasten und dem vom Tastaturlayout erzeugten Text. Tasten werden nie verschluckt; eigene
/// (per SendInput erzeugte) Anschläge und Eingaben in Fenstern von HS-Winfiller+ werden ignoriert.
/// Muss auf einem Thread mit Nachrichtenschleife (UI-Thread) erzeugt werden.
/// </summary>
public sealed class KeyboardHook : IDisposable
{
    private const uint ToUnicodeNoStateChange = 0x4;   // Tastaturzustand (Tottasten) des Ziels nicht verändern

    private readonly LowLevelKeyboardProc _proc;   // Feld hält den Delegate am Leben
    private readonly SynchronizationContext? _context;
    private readonly uint _ownProcessId = (uint)Environment.ProcessId;
    private readonly HashSet<int> _down = [];
    private nint _hook;
    private string? _deadChar;

    /// <summary>VK-Code, Umschalttasten, erzeugter Text (oder null). Wird asynchron im UI-Kontext ausgelöst.</summary>
    public event Action<int, KeyModifiers, string?>? KeyPressed;

    public KeyboardHook()
    {
        _proc = HookProc;
        _context = SynchronizationContext.Current;
        _hook = SetWindowsHookExW(WH_KEYBOARD_LL, _proc, GetModuleHandleW(null), 0);
        if (_hook == 0)
            throw new InvalidOperationException($"Tastatur-Hook konnte nicht eingerichtet werden (Win32-Fehler {Marshal.GetLastWin32Error()}).");
    }

    public void Dispose()
    {
        if (_hook == 0) return;
        UnhookWindowsHookEx(_hook);
        _hook = 0;
    }

    private nint HookProc(int nCode, nint wParam, nint lParam)
    {
        if (nCode >= 0)
        {
            try { Handle((int)wParam, Marshal.PtrToStructure<KBDLLHOOKSTRUCT>(lParam)); }
            catch { /* der Hook darf die Eingabe nie blockieren */ }
        }
        return CallNextHookEx(_hook, nCode, wParam, lParam);
    }

    private void Handle(int msg, KBDLLHOOKSTRUCT k)
    {
        int vk = (int)k.vkCode;
        if (msg is WM_KEYUP or WM_SYSKEYUP)
        {
            _down.Remove(vk);
            return;
        }
        if (msg is not (WM_KEYDOWN or WM_SYSKEYDOWN)) return;
        bool repeat = !_down.Add(vk);
        if ((k.flags & LLKHF_INJECTED) != 0) return;

        var foreground = GetForegroundWindow();
        uint threadId = GetWindowThreadProcessId(foreground, out uint pid);
        if (pid == _ownProcessId) return;
        if (repeat && IsModifier(vk)) return;   // gehaltene Umschalttaste nur einmal melden

        var mods = KeyModifiers.None;
        if (IsDown(0x10, 0xA0, 0xA1)) mods |= KeyModifiers.Shift;
        if (IsDown(0x11, 0xA2, 0xA3)) mods |= KeyModifiers.Ctrl;
        if (IsDown(0x12, 0xA4, 0xA5)) mods |= KeyModifiers.Alt;
        // die gerade gedrückte Umschalttaste selbst zählt nicht als Modifikator
        if (vk is 0x10 or 0xA0 or 0xA1) mods &= ~KeyModifiers.Shift;
        if (vk is 0x11 or 0xA2 or 0xA3) mods &= ~KeyModifiers.Ctrl;
        if (vk is 0x12 or 0xA4 or 0xA5) mods &= ~KeyModifiers.Alt;

        string? text = IsModifier(vk) ? null : Translate(vk, k.scanCode, mods, GetKeyboardLayout(threadId));
        if (_context != null) _context.Post(_ => KeyPressed?.Invoke(vk, mods, text), null);
        else KeyPressed?.Invoke(vk, mods, text);
    }

    private bool IsDown(params int[] vks) => vks.Any(_down.Contains);

    private static bool IsModifier(int vk) => vk is 0x10 or 0x11 or 0x12 or (>= 0xA0 and <= 0xA5) or 0x5B or 0x5C;

    /// <summary>Text, den die Taste im Layout des Zielfensters erzeugt; Tottasten werden mit der nächsten Taste kombiniert.</summary>
    private string? Translate(int vk, uint scanCode, KeyModifiers mods, nint layout)
    {
        var state = new byte[256];
        if (mods.HasFlag(KeyModifiers.Shift)) state[0x10] = state[0xA0] = 0x80;
        if (mods.HasFlag(KeyModifiers.Ctrl)) state[0x11] = state[0xA2] = 0x80;
        if (mods.HasFlag(KeyModifiers.Alt)) state[0x12] = state[0xA5] = 0x80;
        if ((GetKeyState(0x14) & 1) != 0) state[0x14] = 0x01;   // Feststelltaste
        if ((GetKeyState(0x90) & 1) != 0) state[0x90] = 0x01;   // Num-Taste

        var sb = new StringBuilder(8);
        int n = ToUnicodeEx((uint)vk, scanCode, state, sb, sb.Capacity, ToUnicodeNoStateChange, layout);
        if (n < 0)
        {
            _deadChar = sb.Length > 0 ? sb.ToString(0, 1) : null;   // Tottaste: auf das nächste Zeichen warten
            return null;
        }
        string? text = n > 0 ? sb.ToString(0, Math.Min(n, sb.Length)) : null;
        if (_deadChar is { } dead && !IsModifier(vk))
        {
            _deadChar = null;
            text = Combine(dead, text);
        }
        return text;
    }

    private static string? Combine(string dead, string? text)
    {
        if (text == null) return null;
        if (text == " ") return dead;
        char? combining = dead switch
        {
            "^" => '̂', "´" => '́', "`" => '̀', "~" => '̃', "¨" => '̈', "°" => '̊',
            _ => null,
        };
        if (combining != null && text.Length == 1)
        {
            var composed = (text + combining).Normalize(NormalizationForm.FormC);
            if (composed.Length == 1) return composed;
        }
        return dead + text;   // nicht kombinierbar: Windows gibt beide Zeichen aus
    }
}
