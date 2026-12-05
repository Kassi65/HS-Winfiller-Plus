using System.Windows;
using Wpf.Ui.Appearance;

namespace HsWinFiller.App;

internal static class ThemeHelper
{
    public static bool IsDark => ApplicationThemeManager.GetAppTheme() == ApplicationTheme.Dark;

    /// <param name="name">"System", "Light" oder "Dark".</param>
    public static void Apply(string name, Window? window = null)
    {
        switch (name)
        {
            case "Light": ApplicationThemeManager.Apply(ApplicationTheme.Light); break;
            case "Dark": ApplicationThemeManager.Apply(ApplicationTheme.Dark); break;
            default: ApplicationThemeManager.ApplySystemTheme(); break;
        }
    }
}
