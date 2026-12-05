using System.Globalization;
using System.Windows;
using System.Windows.Markup;

namespace HsWinFiller.App;

public partial class App : Application
{
    protected override void OnStartup(StartupEventArgs e)
    {
        // Zahlen in Eingabefeldern (z.B. 0,3) im Format des Benutzers anzeigen und lesen
        FrameworkElement.LanguageProperty.OverrideMetadata(
            typeof(FrameworkElement),
            new FrameworkPropertyMetadata(XmlLanguage.GetLanguage(CultureInfo.CurrentCulture.IetfLanguageTag)));
        base.OnStartup(e);
    }
}
