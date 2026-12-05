namespace HsWinFiller.App;

internal static class HelpText
{
    public const string ScriptCommands = """
        SCRIPTBEFEHLE

        Das Befehlsscript wird zeilenweise abgearbeitet, und zwar für jede Zeile der
        Datentabelle einmal. Das 1. Zeichen einer Scriptzeile ist der Befehl
        (Groß-/Kleinschreibung wird unterschieden), der Rest das Argument.

        Zeichen  Bedeutung                                           Beispiel
        -------  --------------------------------------------------  ----------------
        '        Kommentar                                           'Das ist ein Test
                 'INCLUDE <Datei>: Datendatei, die zum Script gehört 'INCLUDE C:\test.txt
                 (relativer Pfad gilt ab dem Ordner des Scripts)     'INCLUDE daten.txt
        #        ebenfalls Kommentar (Aufzeichnung: Fenstertitel)    #FRechner
        :        Sprungmarke                                         :Ziel1
        G        gehe zur Sprungmarke                                GZiel1

        Tastatur
        K        Tasten senden, auf Verarbeitung warten              KHallo Welt!
        k        Tasten senden, danach kurze Pause (Wartezeit Tasten) k{TAB}
                 Sondertasten: {TAB} {ENTER} {ESC} {F8} {HOME} {END} {PGUP} {PGDN}
                 {LEFT} {RIGHT} {UP} {DOWN} {DEL} {INS} {BS}; {LEFT 3} wiederholt
                 + = Umschalt, ^ = Strg, % = Alt (z.B. ^A, %{F4}); (...) gruppiert
                 Sonderzeichen: {+} {^} {%} {~} {(} {)} {{} {}}
        S        Inhalt der Spalte senden                            S2
        s        wie S, ohne Maskierung von "+" und ohne Warten      s2
        A        Spalte senden; ist sie leer, stattdessen Text       A02ist leer
                 Syntax: A[Spalte, 2 Stellen][Ersatztext]
        V        feste Zelle senden, Syntax V[Zeile][Spalte] (je 2   V0502
                 Stellen); Zeile 5 / Spalte 2, aktuelle Zeile bleibt
        J        Tasten n-mal senden, n steht in der Spalte          J01{F7}
                 Syntax: J[Spalte, 2 Stellen][Tasten]

        Interne Variablen (0..99)
        Q        Variable belegen, Syntax Q[Nr, 2 Stellen][Text]      Q03Hallo
        D        Variable als Tastatureingabe senden                 D03

        Bedingungen (ist sie nicht erfüllt, entfällt der Rest des Scripts für
        diese Tabellenzeile)
        x        Spalte mit Text vergleichen                         x02>""
        X        Spalte mit Zahl vergleichen                         X02>0.3
        q        Spalte mit interner Variable vergleichen            q02=01
                 Syntax: x[Spalte 2 Stellen][Relation][Wert]
                 Relationen:  >  größer   <  kleiner   =  gleich   ! oder <>  ungleich
        y / Y    wie x / X, überspringt aber nur die NÄCHSTE Scriptzeile  Y02>1

        Fenster und Programme
        W / w    Auto-Fokus auf Fenster (Titel oder Teil davon),     WRechner
                 ohne Warten; fehlt es, stoppt das Script
                 (W, F, f: Meldung nur mit „Fehler melden“)
        F        auf Fenster mit genau diesem Titel warten           FRechner
        f        auf Fenster warten, dessen Titel den Text enthält   fechner
        C        warten, bis das zuletzt mit F/f gerufene Fenster zu ist
        R        Programm starten                                    Rcalc.exe
        P / p    Pause in Sekunden                                   P0.5

        Maus
        M        Mausklick an Bildschirmposition XXXX/YYYY           M0012/0123
        m        Mausdoppelklick                                     m0012/0123
                 Positionen mit dem Maus-Helfer ermitteln.

        Ablaufsteuerung
        Z        Zeile neu festlegen: Z4 = Zeile 4, Z+2 = 2 vor        Z4
                 (danach geht es automatisch eine Zeile weiter)
        N        Abbruch mit Meldung ab Tabellenzeile N              N32
        H        Haltepunkt: Ausführung stoppt hier                  H

        AUFZEICHNUNG (Schaltfläche „Aufzeichnen“)
        Tastatureingaben im Zielprogramm werden als k-Zeilen ins Script geschrieben,
        hinter der Zeile mit dem Cursor (bzw. in die Cursorzeile, wenn sie leer ist).
        Vorher gilt die „Wartezeit bei Start“ – in dieser Zeit ins Zielprogramm wechseln.
        Als erste Zeile wird der Titel des Zielfensters als Kommentar notiert, z.B.
        #F*Unbenannt – Editor (ohne „#“ wird daraus ein F-Befehl).
        Jede Sondertaste ({TAB} {ENTER} Pfeile {HOME} {END} {BS} F-Tasten ...) und jede
        Strg-/Alt-Kombination (^c, %{F4}) schließt die Zeile ab, z.B. kMüller{TAB}.
        Mausklicks und Pausen werden nicht aufgenommen.
        Ende: 3× hintereinander Strg drücken oder STOP.

        NOT-AUS: Taste PAUSE oder Strg+Alt+X (global), oder Schaltfläche STOP.
        """;
}
