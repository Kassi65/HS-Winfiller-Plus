using System.Runtime.InteropServices;
using HsWinFiller.Core;
using static HsWinFiller.Windows.NativeMethods;

namespace HsWinFiller.Windows;

/// <summary>Sendet Tasten per SendInput (Ersatz für VB6-SendKeys).</summary>
public sealed class Win32Keyboard : IKeyboard
{
    /// <summary>So lange bleibt eine Taste gedrückt (Taste runter und hoch getrennt senden).</summary>
    private const int KeyHoldMs = 10;
    /// <summary>Pause zwischen zwei Anschlägen, damit langsame Zielanwendungen keine Taste verschlucken.</summary>
    private const int StrokeDelayMs = 20;
    private const int WaitDelayMs = 20;

    public async Task SendAsync(string keys, bool wait, CancellationToken ct)
    {
        // Timer auf 1 ms stellen: sonst dauert eine kurze Pause je nach System 1 bis 16 ms
        timeBeginPeriod(1);
        try
        {
            foreach (var stroke in SendKeysParser.Parse(keys))
            {
                ct.ThrowIfCancellationRequested();
                var (down, up) = Build(stroke);
                Send(down);
                try { await Task.Delay(KeyHoldMs, ct); }
                finally { Send(up); }   // auch bei STOP loslassen, sonst bleibt z.B. Strg hängen
                await Task.Delay(StrokeDelayMs, ct);
            }
            if (wait) await Task.Delay(WaitDelayMs, ct);
        }
        finally
        {
            timeEndPeriod(1);
        }
    }

    /// <summary>Eingaben für "Taste runter" (Umschalttasten zuerst) und "Taste hoch" (Umschalttasten zuletzt).</summary>
    private static (INPUT[] Down, INPUT[] Up) Build(KeyStroke stroke)
    {
        var mods = stroke.Modifiers;
        ushort vk;
        bool unicode = false;

        if (stroke.Char is { } ch)
        {
            short scan = VkKeyScanW(ch);
            if (scan == -1)
            {
                unicode = true;   // Zeichen gibt es auf dem Tastaturlayout nicht
                vk = 0;
            }
            else
            {
                vk = (ushort)(scan & 0xFF);
                int state = (scan >> 8) & 0xFF;   // 1 = Shift, 2 = Strg, 4 = Alt (AltGr = Strg+Alt)
                if ((state & 1) != 0) mods |= KeyModifiers.Shift;
                if ((state & 2) != 0) mods |= KeyModifiers.Ctrl;
                if ((state & 4) != 0) mods |= KeyModifiers.Alt;
            }
        }
        else vk = (ushort)stroke.VirtualKey;

        if (unicode)
            return ([UnicodeKey(stroke.Char!.Value, false)], [UnicodeKey(stroke.Char!.Value, true)]);

        var down = new List<INPUT>();
        var up = new List<INPUT>();
        if (mods.HasFlag(KeyModifiers.Shift)) down.Add(Key(VK_SHIFT, false));
        if (mods.HasFlag(KeyModifiers.Ctrl)) down.Add(Key(VK_CONTROL, false));
        if (mods.HasFlag(KeyModifiers.Alt)) down.Add(Key(VK_MENU, false));
        down.Add(Key(vk, false));
        up.Add(Key(vk, true));
        if (mods.HasFlag(KeyModifiers.Alt)) up.Add(Key(VK_MENU, true));
        if (mods.HasFlag(KeyModifiers.Ctrl)) up.Add(Key(VK_CONTROL, true));
        if (mods.HasFlag(KeyModifiers.Shift)) up.Add(Key(VK_SHIFT, true));
        return (down.ToArray(), up.ToArray());
    }

    private static void Send(INPUT[] inputs)
    {
        if (SendInput((uint)inputs.Length, inputs, Marshal.SizeOf<INPUT>()) == 0)
            throw new InvalidOperationException(
                $"Tasten konnten nicht gesendet werden (Win32-Fehler {Marshal.GetLastWin32Error()}). " +
                "Läuft das Zielprogramm mit Administratorrechten, muss HS-Winfiller+ ebenfalls als Administrator gestartet werden.");
    }

    private static INPUT Key(ushort vk, bool up)
    {
        uint flags = up ? KEYEVENTF_KEYUP : 0;
        if (vk is >= 0x21 and <= 0x28 or 0x2D or 0x2E or 0x6F) flags |= KEYEVENTF_EXTENDEDKEY;   // Pfeile, Pos1/Ende, Bild, Einfg/Entf
        return new INPUT
        {
            type = INPUT_KEYBOARD,
            u = { ki = new KEYBDINPUT { wVk = vk, wScan = (ushort)MapVirtualKeyW(vk, 0), dwFlags = flags } },
        };
    }

    private static INPUT Key(int vk, bool up) => Key((ushort)vk, up);

    private static INPUT UnicodeKey(char c, bool up) => new()
    {
        type = INPUT_KEYBOARD,
        u = { ki = new KEYBDINPUT { wScan = c, dwFlags = KEYEVENTF_UNICODE | (up ? KEYEVENTF_KEYUP : 0) } },
    };
}
