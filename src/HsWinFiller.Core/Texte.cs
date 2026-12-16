using System.Resources;
using HubeSoft.Design;

namespace HsWinFiller.Core;

/// <summary>
/// Alle Texte des Programms: Texte.resx (Englisch, gilt als Rückfall) sowie Texte.de/.es/.fr.resx.
/// Neuer Text = Schlüssel in allen vier Dateien; prüfen mit <c>tools\Pruefe-Sprachen.ps1</c>.
/// Einbinden mit <c>using static HsWinFiller.Core.Texte;</c>, in XAML mit <c>{local:T Schlüssel}</c>.
/// </summary>
public static class Texte
{
    private static readonly ResourceManager Ressourcen = new(typeof(Texte));

    /// <summary>Text in der aktiven Sprache.</summary>
    public static string T(string schluessel) => Ressourcen.GetString(schluessel, Sprache.UiKultur) ?? schluessel;

    /// <summary>Text mit Platzhaltern ({0}, {1} …); Zahlen passend zur Sprache.</summary>
    public static string F(string schluessel, params object?[] werte) => string.Format(Sprache.Kultur, T(schluessel), werte);
}
