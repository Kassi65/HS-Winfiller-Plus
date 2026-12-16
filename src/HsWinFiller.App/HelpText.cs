using HubeSoft.Design;

namespace HsWinFiller.App;

/// <summary>Befehlsübersicht für das Hilfefenster, je Sprache. Änderungen in allen vier Fassungen nachziehen.</summary>
internal static class HelpText
{
    public static string ScriptCommands => Sprache.Aktiv switch
    {
        "de" => De,
        "es" => Es,
        "fr" => Fr,
        _ => En,
    };

    private const string De = """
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

    private const string En = """
        SCRIPT COMMANDS

        The command script is processed line by line, once for every row of the data
        table. The 1st character of a script line is the command (upper and lower
        case differ), the rest is its argument.

        Char     Meaning                                             Example
        -------  --------------------------------------------------  ----------------
        '        comment                                             'This is a test
                 'INCLUDE <file>: data file belonging to the script  'INCLUDE C:\test.txt
                 (a relative path starts at the script's folder)     'INCLUDE data.txt
        #        also a comment (recording: window title)            #FCalculator
        :        jump label                                          :Target1
        G        go to a jump label                                  GTarget1

        Keyboard
        K        send keys, wait until they are processed            KHello world!
        k        send keys, then a short pause (delay after k)       k{TAB}
                 Special keys: {TAB} {ENTER} {ESC} {F8} {HOME} {END} {PGUP} {PGDN}
                 {LEFT} {RIGHT} {UP} {DOWN} {DEL} {INS} {BS}; {LEFT 3} repeats
                 + = Shift, ^ = Ctrl, % = Alt (e.g. ^A, %{F4}); (...) groups
                 Special characters: {+} {^} {%} {~} {(} {)} {{} {}}
        S        send the contents of a column                       S2
        s        like S, without masking "+" and without waiting     s2
        A        send a column; if it is empty, the text instead     A02is empty
                 Syntax: A[column, 2 digits][fallback text]
        V        send a fixed cell, syntax V[row][column] (2 digits  V0502
                 each); row 5 / column 2, the current row stays
        J        send keys n times, n is in the column               J01{F7}
                 Syntax: J[column, 2 digits][keys]

        Internal variables (0..99)
        Q        set a variable, syntax Q[no., 2 digits][text]       Q03Hello
        D        send a variable as typed input                      D03

        Conditions (if not met, the rest of the script is skipped for this table row)
        x        compare a column with text                          x02>""
        X        compare a column with a number                      X02>0.3
        q        compare a column with an internal variable          q02=01
                 Syntax: x[column 2 digits][relation][value]
                 Relations:  >  greater   <  less   =  equal   ! or <>  not equal
        y / Y    like x / X, but skips only the NEXT script line     Y02>1

        Windows and programs
        W / w    focus a window (title or part of it), without       WCalculator
                 waiting; if it is missing, the script stops
                 (W, F, f: message only with "Report errors")
        F        wait for a window with exactly this title           FCalculator
        f        wait for a window whose title contains the text     falculat
        C        wait until the window last called with F/f is closed
        R        start a program                                     Rcalc.exe
        P / p    pause in seconds                                    P0.5

        Mouse
        M        mouse click at screen position XXXX/YYYY            M0012/0123
        m        mouse double-click                                  m0012/0123
                 Find positions with the mouse helper.

        Flow control
        Z        set the row: Z4 = row 4, Z+2 = 2 ahead              Z4
                 (afterwards it moves on by one row automatically)
        N        cancel with a message from table row N              N32
        H        breakpoint: execution stops here                    H

        RECORDING (button "Record")
        Typing in the target program is written into the script as k lines, after the
        line with the cursor (or into the cursor line if it is empty).
        "Delay at start" applies first – switch to the target program during this time.
        The first line notes the title of the target window as a comment, e.g.
        #F*Untitled – Editor (without "#" it becomes an F command).
        Every special key ({TAB} {ENTER} arrows {HOME} {END} {BS} F keys ...) and every
        Ctrl/Alt combination (^c, %{F4}) ends the line, e.g. kSmith{TAB}.
        Mouse clicks and pauses are not recorded.
        To end: press Ctrl 3 times in a row, or STOP.

        EMERGENCY STOP: PAUSE key or Ctrl+Alt+X (global), or the STOP button.
        """;

    private const string Es = """
        ÓRDENES DEL SCRIPT

        El script de órdenes se ejecuta línea por línea, una vez por cada fila de la
        tabla de datos. El 1.er carácter de una línea es la orden (se distinguen
        mayúsculas y minúsculas); el resto es su argumento.

        Carácter Significado                                         Ejemplo
        -------  --------------------------------------------------  ----------------
        '        comentario                                          'Esto es una prueba
                 'INCLUDE <archivo>: archivo de datos del script     'INCLUDE C:\test.txt
                 (una ruta relativa parte de la carpeta del script)  'INCLUDE datos.txt
        #        también comentario (grabación: título de ventana)   #FCalculadora
        :        etiqueta de salto                                   :Destino1
        G        ir a una etiqueta                                   GDestino1

        Teclado
        K        enviar teclas y esperar a que se procesen           K¡Hola mundo!
        k        enviar teclas y hacer una pausa (espera tras k)     k{TAB}
                 Teclas especiales: {TAB} {ENTER} {ESC} {F8} {HOME} {END} {PGUP}
                 {PGDN} {LEFT} {RIGHT} {UP} {DOWN} {DEL} {INS} {BS}; {LEFT 3} repite
                 + = Mayús, ^ = Ctrl, % = Alt (p. ej. ^A, %{F4}); (...) agrupa
                 Caracteres especiales: {+} {^} {%} {~} {(} {)} {{} {}}
        S        enviar el contenido de una columna                  S2
        s        como S, sin proteger "+" y sin esperar              s2
        A        enviar la columna; si está vacía, el texto          A02vacía
                 Sintaxis: A[columna, 2 cifras][texto alternativo]
        V        enviar una celda fija, V[fila][columna] (2 cifras   V0502
                 cada una); fila 5 / columna 2, la fila actual no cambia
        J        enviar las teclas n veces; n está en la columna     J01{F7}
                 Sintaxis: J[columna, 2 cifras][teclas]

        Variables internas (0..99)
        Q        asignar una variable, Q[n.º, 2 cifras][texto]       Q03Hola
        D        enviar una variable como pulsaciones                D03

        Condiciones (si no se cumple, se omite el resto del script en esta fila)
        x        comparar una columna con un texto                   x02>""
        X        comparar una columna con un número                  X02>0.3
        q        comparar una columna con una variable interna       q02=01
                 Sintaxis: x[columna 2 cifras][relación][valor]
                 Relaciones:  >  mayor   <  menor   =  igual   ! o <>  distinto
        y / Y    como x / X, pero solo omite la línea SIGUIENTE      Y02>1

        Ventanas y programas
        W / w    dar el foco a una ventana (título o parte), sin     WCalculadora
                 esperar; si no existe, el script se detiene
                 (W, F, f: mensaje solo con «Avisar de errores»)
        F        esperar una ventana con exactamente ese título      FCalculadora
        f        esperar una ventana cuyo título contenga el texto   falculad
        C        esperar a que se cierre la última ventana de F/f
        R        iniciar un programa                                 Rcalc.exe
        P / p    pausa en segundos                                   P0.5

        Ratón
        M        clic del ratón en la posición XXXX/YYYY             M0012/0123
        m        doble clic                                          m0012/0123
                 Obtenga las posiciones con la ayuda del ratón.

        Control del flujo
        Z        fijar la fila: Z4 = fila 4, Z+2 = 2 adelante        Z4
                 (después avanza automáticamente una fila)
        N        cancelar con mensaje a partir de la fila N          N32
        H        punto de parada: la ejecución se detiene aquí       H

        GRABACIÓN (botón «Grabar»)
        Lo que se teclea en el programa de destino se escribe en el script como líneas
        k, después de la línea del cursor (o en ella, si está vacía). Antes se aplica
        «Espera al iniciar»: cambie entretanto al programa de destino.
        La primera línea anota como comentario el título de la ventana de destino,
        p. ej. #F*Sin título – Editor (sin «#» se convierte en una orden F).
        Cada tecla especial ({TAB} {ENTER} flechas {HOME} {END} {BS} teclas F ...) y
        cada combinación con Ctrl/Alt (^c, %{F4}) cierra la línea, p. ej. kGarcía{TAB}.
        No se graban los clics ni las pausas.
        Fin: pulse Ctrl 3 veces seguidas o STOP.

        PARADA DE EMERGENCIA: tecla PAUSA o Ctrl+Alt+X (global), o el botón STOP.
        """;

    private const string Fr = """
        COMMANDES DU SCRIPT

        Le script de commandes est exécuté ligne par ligne, une fois pour chaque ligne
        du tableau de données. Le 1er caractère d'une ligne est la commande
        (majuscules et minuscules diffèrent), le reste est son argument.

        Caract.  Signification                                       Exemple
        -------  --------------------------------------------------  ----------------
        '        commentaire                                         'Ceci est un test
                 'INCLUDE <fichier> : fichier de données du script   'INCLUDE C:\test.txt
                 (un chemin relatif part du dossier du script)       'INCLUDE donnees.txt
        #        commentaire aussi (frappe : titre de fenêtre)       #FCalculatrice
        :        étiquette de saut                                   :Cible1
        G        aller à une étiquette                               GCible1

        Clavier
        K        envoyer des touches et attendre leur traitement     KBonjour !
        k        envoyer des touches puis faire une pause (après k)  k{TAB}
                 Touches spéciales : {TAB} {ENTER} {ESC} {F8} {HOME} {END} {PGUP}
                 {PGDN} {LEFT} {RIGHT} {UP} {DOWN} {DEL} {INS} {BS} ; {LEFT 3} répète
                 + = Maj, ^ = Ctrl, % = Alt (p. ex. ^A, %{F4}) ; (...) regroupe
                 Caractères spéciaux : {+} {^} {%} {~} {(} {)} {{} {}}
        S        envoyer le contenu d'une colonne                    S2
        s        comme S, sans protéger "+" et sans attendre         s2
        A        envoyer la colonne ; si elle est vide, le texte     A02vide
                 Syntaxe : A[colonne, 2 chiffres][texte de remplacement]
        V        envoyer une cellule fixe, V[ligne][colonne] (2      V0502
                 chiffres chacun) ; ligne 5 / colonne 2, ligne actuelle inchangée
        J        envoyer les touches n fois, n est dans la colonne   J01{F7}
                 Syntaxe : J[colonne, 2 chiffres][touches]

        Variables internes (0..99)
        Q        définir une variable, Q[n°, 2 chiffres][texte]      Q03Bonjour
        D        envoyer une variable comme saisie clavier           D03

        Conditions (non remplie : le reste du script est sauté pour cette ligne)
        x        comparer une colonne à un texte                     x02>""
        X        comparer une colonne à un nombre                    X02>0.3
        q        comparer une colonne à une variable interne         q02=01
                 Syntaxe : x[colonne 2 chiffres][relation][valeur]
                 Relations :  >  plus grand  <  plus petit  =  égal  ! ou <>  différent
        y / Y    comme x / X, mais ne saute que la ligne SUIVANTE    Y02>1

        Fenêtres et programmes
        W / w    activer une fenêtre (titre ou partie), sans         WCalculatrice
                 attendre ; si elle manque, le script s'arrête
                 (W, F, f : message seulement avec « Signaler les erreurs »)
        F        attendre une fenêtre portant exactement ce titre    FCalculatrice
        f        attendre une fenêtre dont le titre contient le texte  falculat
        C        attendre la fermeture de la dernière fenêtre F/f
        R        démarrer un programme                               Rcalc.exe
        P / p    pause en secondes                                   P0.5

        Souris
        M        clic de souris à la position XXXX/YYYY              M0012/0123
        m        double-clic                                         m0012/0123
                 Relevez les positions avec l'aide de la souris.

        Contrôle du déroulement
        Z        définir la ligne : Z4 = ligne 4, Z+2 = 2 plus loin  Z4
                 (ensuite on avance automatiquement d'une ligne)
        N        arrêt avec message à partir de la ligne N           N32
        H        point d'arrêt : l'exécution s'arrête ici            H

        ENREGISTREMENT DE LA FRAPPE (bouton « Enregistrer la frappe »)
        La frappe dans le programme cible est écrite dans le script sous forme de
        lignes k, après la ligne du curseur (ou dans celle-ci si elle est vide).
        Le « Délai au démarrage » s'applique d'abord : passez au programme cible.
        La première ligne note en commentaire le titre de la fenêtre cible, p. ex.
        #F*Sans titre – Éditeur (sans « # », elle devient une commande F).
        Chaque touche spéciale ({TAB} {ENTER} flèches {HOME} {END} {BS} touches F ...)
        et chaque combinaison Ctrl/Alt (^c, %{F4}) termine la ligne, p. ex.
        kDupont{TAB}. Les clics et les pauses ne sont pas enregistrés.
        Fin : appuyez 3 fois de suite sur Ctrl, ou STOP.

        ARRÊT D'URGENCE : touche PAUSE ou Ctrl+Alt+X (global), ou le bouton STOP.
        """;
}
