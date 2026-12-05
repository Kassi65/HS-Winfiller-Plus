namespace HsWinFiller.Core;

[Flags]
public enum KeyModifiers { None = 0, Shift = 1, Ctrl = 2, Alt = 4 }

/// <summary>
/// Ein Tastenanschlag. Entweder ein Zeichen (<see cref="Char"/>) oder eine Sondertaste
/// (<see cref="VirtualKey"/>, Windows-VK-Code), jeweils mit Umschalttasten.
/// </summary>
public readonly record struct KeyStroke(KeyModifiers Modifiers, char? Char, int VirtualKey);

/// <summary>
/// Zerlegt Text im VB6-SendKeys-Format: <c>+ ^ %</c> = Umschalt/Strg/Alt (auch für Gruppen mit
/// Klammern), <c>~</c> = Enter, <c>{TAB}</c>, <c>{F8}</c>, <c>{LEFT 3}</c> (Wiederholung),
/// <c>{+}</c> {^} {%} {~} {(} {)} {{} {}} für Sonderzeichen.
/// </summary>
public static class SendKeysParser
{
    private static readonly Dictionary<string, int> Named = new(StringComparer.OrdinalIgnoreCase)
    {
        ["BACKSPACE"] = 0x08, ["BS"] = 0x08, ["BKSP"] = 0x08, ["BREAK"] = 0x03,
        ["CAPSLOCK"] = 0x14, ["DELETE"] = 0x2E, ["DEL"] = 0x2E, ["DOWN"] = 0x28, ["END"] = 0x23,
        ["ENTER"] = 0x0D, ["ESC"] = 0x1B, ["HELP"] = 0x2F, ["HOME"] = 0x24, ["INSERT"] = 0x2D,
        ["INS"] = 0x2D, ["LEFT"] = 0x25, ["NUMLOCK"] = 0x90, ["PGDN"] = 0x22, ["PGUP"] = 0x21,
        ["PRTSC"] = 0x2C, ["RIGHT"] = 0x27, ["SCROLLLOCK"] = 0x91, ["TAB"] = 0x09, ["UP"] = 0x26,
        ["ADD"] = 0x6B, ["SUBTRACT"] = 0x6D, ["MULTIPLY"] = 0x6A, ["DIVIDE"] = 0x6F,
    };

    /// <summary>Namen für die Aufzeichnung (gleiche Schreibweise wie die Tasten-Palette).</summary>
    private static readonly Dictionary<int, string> NamesByVk = new()
    {
        [0x08] = "BS", [0x09] = "TAB", [0x0D] = "ENTER", [0x1B] = "ESC", [0x21] = "PGUP", [0x22] = "PGDN",
        [0x23] = "END", [0x24] = "HOME", [0x25] = "LEFT", [0x26] = "UP", [0x27] = "RIGHT", [0x28] = "DOWN",
        [0x2D] = "INSERT", [0x2E] = "DEL",
    };

    /// <summary>SendKeys-Name einer Sondertaste ("TAB", "F8" ...) oder null, wenn es keinen gibt.</summary>
    public static string? KeyName(int virtualKey) =>
        NamesByVk.TryGetValue(virtualKey, out var name) ? name
        : virtualKey is >= 0x70 and <= 0x7F ? "F" + (virtualKey - 0x70 + 1)
        : null;

    /// <summary>Schreibt ein Zeichen so, dass <see cref="Parse"/> es wörtlich sendet (+ ^ % ~ ( ) { } → {x}).</summary>
    public static string EscapeChar(char c) => c is '+' or '^' or '%' or '~' or '(' or ')' or '{' or '}' ? "{" + c + "}" : c.ToString();

    public static IReadOnlyList<KeyStroke> Parse(string text)
    {
        var result = new List<KeyStroke>();
        int i = 0;
        ParseInto(text, ref i, KeyModifiers.None, result, inGroup: false);
        return result;
    }

    private static void ParseInto(string s, ref int i, KeyModifiers groupMods, List<KeyStroke> output, bool inGroup)
    {
        var pending = KeyModifiers.None;   // + ^ % vor dem nächsten Zeichen/Gruppe
        while (i < s.Length)
        {
            char c = s[i];
            switch (c)
            {
                case '+': pending |= KeyModifiers.Shift; i++; continue;
                case '^': pending |= KeyModifiers.Ctrl; i++; continue;
                case '%': pending |= KeyModifiers.Alt; i++; continue;
                case '(':
                    i++;
                    ParseInto(s, ref i, groupMods | pending, output, inGroup: true);
                    pending = KeyModifiers.None;
                    continue;
                case ')':
                    i++;
                    if (inGroup) return;
                    continue;   // überzählige Klammer ignorieren
                case '~':
                    output.Add(new KeyStroke(groupMods | pending, null, 0x0D));
                    i++;
                    break;
                case '{':
                    ParseBraces(s, ref i, groupMods | pending, output);
                    break;
                default:
                    output.Add(new KeyStroke(groupMods | pending, c, 0));
                    i++;
                    break;
            }
            pending = KeyModifiers.None;
        }
    }

    private static void ParseBraces(string s, ref int i, KeyModifiers mods, List<KeyStroke> output)
    {
        // "{x}" mit genau einem Zeichen x (auch {+} {{} {}} {(} ...): Zeichen wörtlich
        if (i + 2 < s.Length && s[i + 2] == '}')
        {
            output.Add(new KeyStroke(mods, s[i + 1], 0));
            i += 3;
            return;
        }

        int close = s.IndexOf('}', i + 1);
        if (close < 0)
        {
            output.Add(new KeyStroke(mods, '{', 0));   // unvollständig: wörtlich senden
            i++;
            return;
        }

        string body = s[(i + 1)..close];
        i = close + 1;
        string name = body;
        int repeat = 1;
        int space = body.LastIndexOf(' ');
        if (space > 0 && int.TryParse(body[(space + 1)..], out var n) && n >= 0)
        {
            name = body[..space].Trim();
            repeat = n;
        }

        KeyStroke stroke;
        if (Named.TryGetValue(name, out var vk)) stroke = new KeyStroke(mods, null, vk);
        else if (name.Length is 2 or 3 && (name[0] is 'F' or 'f') && int.TryParse(name[1..], out var f) && f is >= 1 and <= 16)
            stroke = new KeyStroke(mods, null, 0x70 + f - 1);
        else if (name.Length == 1) stroke = new KeyStroke(mods, name[0], 0);
        else
        {
            // unbekannter Name: Text wörtlich senden
            foreach (var ch in "{" + body + "}") output.Add(new KeyStroke(KeyModifiers.None, ch, 0));
            return;
        }
        for (int r = 0; r < repeat; r++) output.Add(stroke);
    }
}
