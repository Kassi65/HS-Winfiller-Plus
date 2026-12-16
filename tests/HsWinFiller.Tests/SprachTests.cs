using HsWinFiller.Core;
using HubeSoft.Design;
using Xunit;
using static HsWinFiller.Core.Texte;

// Die Sprache gilt programmweit – Tests nacheinander, damit sie sich nicht gegenseitig umstellen
[assembly: CollectionBehavior(DisableTestParallelization = true)]

namespace HsWinFiller.Tests;

/// <summary>Texte in mehreren Sprachen und die davon unabhängigen Formate.</summary>
public sealed class SprachTests : IDisposable
{
    public void Dispose()
    {
        ExcelImporter.Culture = null;
        Sprache.Setzen("de");
    }

    [Theory]
    [InlineData("de", "Fenster nicht gefunden (X)", "Zeile: 1 / Spalte: 2   (Tabelle: 3 Zeilen)")]
    [InlineData("en", "Window not found (X)", "Row: 1 / column: 2   (table: 3 rows)")]
    [InlineData("es", "Ventana no encontrada (X)", "Fila: 1 / columna: 2   (tabla: 3 filas)")]
    [InlineData("fr", "Fenêtre introuvable (X)", "Ligne : 1 / colonne : 2   (tableau : 3 lignes)")]
    public void Meldungen_je_Sprache(string code, string fehler, string position)
    {
        Sprache.Setzen(code);
        Assert.Equal(fehler, F("Err_Fenster", "X"));
        Assert.Equal(position, F("Pos", 1, 2, 3));
    }

    [Fact]
    public void Schalter_lang_hat_Vorrang_und_wird_entfernt()
    {
        var rest = Sprache.Start(["/lang:fr", "Beispiel.fil"], "es");
        Assert.Equal("fr", Sprache.Aktiv);
        Assert.Equal(["Beispiel.fil"], rest);

        Sprache.Start([], "es");
        Assert.Equal("es", Sprache.Aktiv);
    }

    [Fact]
    public void Unbekannte_Sprache_gilt_als_wie_Windows()
    {
        Sprache.Setzen("xx");
        Assert.Equal(Sprache.System, Sprache.Wahl);
    }
}
