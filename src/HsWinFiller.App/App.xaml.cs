using System.Globalization;
using System.Windows;
using System.Windows.Markup;
using HsWinFiller.Core;
using HsWinFiller.Windows;
using HubeSoft.Design;

namespace HsWinFiller.App;

public partial class App : Application
{
    /// <summary>Beim Aufruf übergebenes Script (ohne den Startparameter /lang).</summary>
    public static string? ScriptArgument { get; private set; }

    protected override void OnStartup(StartupEventArgs e)
    {
        // Importierte Tabellenwerte folgen der Windows-Region, nicht der Programmsprache
        ExcelImporter.Culture = CultureInfo.CurrentCulture;
        // gespeicherte bzw. Windows-Sprache; /lang:de|en|es|fr hat Vorrang
        var rest = Sprache.Start(e.Args, RegistrySettings.Load().Language);
        ScriptArgument = rest.Length > 0 ? rest[0] : null;

        FrameworkElement.LanguageProperty.OverrideMetadata(
            typeof(FrameworkElement),
            new FrameworkPropertyMetadata(XmlLanguage.GetLanguage(Sprache.Kultur.IetfLanguageTag)));
        base.OnStartup(e);
    }
}
