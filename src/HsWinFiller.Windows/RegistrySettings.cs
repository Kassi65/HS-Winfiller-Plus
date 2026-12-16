using System.Globalization;
using Microsoft.Win32;

namespace HsWinFiller.Windows;

/// <summary>Benutzereinstellungen, gespeichert unter HKEY_CURRENT_USER\Software\HS-Winfiller+.</summary>
public sealed class AppSettings
{
    public string LastScript { get; set; } = "";
    public string LastData { get; set; } = "";
    public double StartDelaySeconds { get; set; }
    public double KeyDelaySeconds { get; set; } = 0.3;
    public double WindowWaitSeconds { get; set; } = 0.5;
    public int WindowRetries { get; set; } = 50;
    public bool ReportWindowNotFound { get; set; }
    public bool AlwaysOnTop { get; set; }
    /// <summary>"System", "Light" oder "Dark".</summary>
    public string Theme { get; set; } = "System";
    /// <summary>"system" (wie Windows), "de", "en", "es" oder "fr".</summary>
    public string Language { get; set; } = "system";
}

public static class RegistrySettings
{
    public const string KeyPath = @"Software\HS-Winfiller+";
    private const string LegacyKeyPath = @"Software\VB and VBA Program Settings\HS_WinFiller\Settings";

    public static AppSettings Load()
    {
        var s = new AppSettings();
        using var key = Registry.CurrentUser.OpenSubKey(KeyPath);
        if (key == null)
        {
            MigrateLegacy(s);   // erster Start: letzte Dateien aus dem VB6-Programm übernehmen
            return s;
        }
        s.LastScript = Str(key, "LastScript", s.LastScript);
        s.LastData = Str(key, "LastData", s.LastData);
        s.StartDelaySeconds = Dbl(key, "StartDelaySeconds", s.StartDelaySeconds);
        s.KeyDelaySeconds = Dbl(key, "KeyDelaySeconds", s.KeyDelaySeconds);
        s.WindowWaitSeconds = Dbl(key, "WindowWaitSeconds", s.WindowWaitSeconds);
        s.WindowRetries = (int)Dbl(key, "WindowRetries", s.WindowRetries);
        s.ReportWindowNotFound = Dbl(key, "ReportWindowNotFound", 0) != 0;
        s.AlwaysOnTop = Dbl(key, "AlwaysOnTop", 0) != 0;
        s.Theme = Str(key, "Theme", s.Theme);
        s.Language = Str(key, "Language", s.Language);
        return s;
    }

    public static void Save(AppSettings s)
    {
        using var key = Registry.CurrentUser.CreateSubKey(KeyPath);
        key.SetValue("LastScript", s.LastScript);
        key.SetValue("LastData", s.LastData);
        key.SetValue("StartDelaySeconds", s.StartDelaySeconds.ToString(CultureInfo.InvariantCulture));
        key.SetValue("KeyDelaySeconds", s.KeyDelaySeconds.ToString(CultureInfo.InvariantCulture));
        key.SetValue("WindowWaitSeconds", s.WindowWaitSeconds.ToString(CultureInfo.InvariantCulture));
        key.SetValue("WindowRetries", s.WindowRetries, RegistryValueKind.DWord);
        key.SetValue("ReportWindowNotFound", s.ReportWindowNotFound ? 1 : 0, RegistryValueKind.DWord);
        key.SetValue("AlwaysOnTop", s.AlwaysOnTop ? 1 : 0, RegistryValueKind.DWord);
        key.SetValue("Theme", s.Theme);
        key.SetValue("Language", s.Language);
    }

    /// <summary>Liest einmalig die Dateipfade, die das VB6-Programm per SaveSetting abgelegt hat.</summary>
    private static void MigrateLegacy(AppSettings s)
    {
        using var old = Registry.CurrentUser.OpenSubKey(LegacyKeyPath);
        if (old == null) return;
        s.LastScript = Str(old, "LastBDat", "");
        s.LastData = Str(old, "LastDDat", "");
    }

    private static string Str(RegistryKey key, string name, string fallback) =>
        key.GetValue(name) as string ?? fallback;

    private static double Dbl(RegistryKey key, string name, double fallback) => key.GetValue(name) switch
    {
        int i => i,
        string t when double.TryParse(t, NumberStyles.Float, CultureInfo.InvariantCulture, out var d) => d,
        _ => fallback,
    };
}
