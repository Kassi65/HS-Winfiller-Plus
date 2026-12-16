"""Texte der Anleitung: Französisch.

Die geschützten Leerzeichen vor : ; ! ? setzt make-manual.py ein, hier genügen normale.
"""

T = {
    "datei": "HS-Winfiller+_Guide.pdf",
    "titel": "Manuel d’utilisation",
    "untertitel": "Lecteur de macros clavier",
    "seite": "Page",
    "inhalt": "Sommaire",
    "tipp": "Astuce",
    "hinweis": "Remarque",
    "kapitel": [
        "Qu’est-ce que HS-Winfiller+ ?", "Démarrage et réglages", "La fenêtre principale",
        "Prise en main : exécuter un script", "Le tableau de données", "Le script de commandes",
        "Liste des commandes", "Codes des touches", "Commandes de souris", "Paramètres (délais)",
        "Annulation, raccourcis clavier, journal", "Exemples", "Conseils et dépannage",
        "Différences avec la version 1.x",
    ],

    # 1
    "was_1": "HS-Winfiller+ reporte automatiquement les données d’un tableau dans les masques de saisie d’autres "
             "programmes Windows, par exemple une gestion d’articles ou de clients. Il tape les valeurs comme si "
             "quelqu’un était au clavier : contenu du champ, tabulation, contenu suivant, Entrée …",
    "was_2": "Deux fichiers pilotent le déroulement :",
    "was_dateien": [
        "<b>Tableau de données</b> : un fichier texte séparé par des tabulations (<font name='Mono'>.txt</font> ou "
        "<font name='Mono'>.dat</font>), p. ex. enregistré depuis Excel au format « Texte (séparateur : "
        "tabulation) », ou un fichier Excel importé directement. Chaque ligne est un enregistrement.",
        "<b>Script de commandes</b> (<font name='Mono'>.fil</font>) : définit ligne par ligne ce qui est saisi : "
        "quelle colonne, quelles touches, quelle fenêtre attendre, etc.",
    ],
    "was_3": "Le script est exécuté de haut en bas <b>une fois pour chaque ligne du tableau</b> : soit pour une "
             "seule ligne (« Une ligne »), soit automatiquement pour toutes les suivantes (« En boucle »).",
    "was_kasten": "HS-Winfiller+ succède au programme VB6 <b>HS_WinFiller 1.x</b>. Les scripts "
                  "<font name='Mono'>.fil</font> et les fichiers de données existants peuvent être réutilisés tels "
                  "quels.",

    # 2
    "start": [
        "Le programme se compose d’un seul fichier, <font name='Mono'>HS-Winfiller+.exe</font>. Aucune installation "
        "n’est nécessaire : copiez le fichier dans un dossier quelconque et lancez-le par un double-clic.",
        "Configuration requise : Windows 10 ou 11 (64 bits). Aucun autre logiciel (.NET, runtime VB, OCX) n’est "
        "nécessaire.",
        "<b>Langue :</b> français, anglais, allemand et espagnol. Au premier démarrage, la langue d’affichage de "
        "Windows est utilisée (l’anglais pour toute autre langue). On en change avec le bouton <b>globe</b> en haut "
        "à droite ; la fenêtre change aussitôt. « Comme Windows » suit de nouveau la langue de Windows.",
        "Au démarrage, le dernier script et le dernier tableau utilisés sont chargés automatiquement.",
        "Un script peut être indiqué au lancement : "
        "<font name='Mono'>HS-Winfiller+.exe \"C:\\Scripts\\Exemple.fil\"</font>. Avec "
        "<font name='Mono'>/lang:fr</font>, <font name='Mono'>en</font>, <font name='Mono'>de</font> ou "
        "<font name='Mono'>es</font>, on fixe la langue pour ce seul démarrage.",
        "Tous les réglages (délais, derniers fichiers, langue, apparence, « toujours au premier plan ») sont "
        "enregistrés à la fermeture dans le registre sous "
        "<font name='Mono'>HKEY_CURRENT_USER\\Software\\HS-Winfiller+</font>.",
        "Au tout premier démarrage, HS-Winfiller+ reprend les derniers fichiers utilisés par l’ancien programme "
        "HS_WinFiller 1.x, s’il y en a.",
    ],

    # 3
    "kopf_bereiche": ["N°", "Zone", "Fonction"],
    "bereiche": [
        ("Barre de commandes", "Ouvrir/enregistrer le script, ouvrir/enregistrer le tableau, import Excel. À droite : "
                               "langue (globe), apparence (Système, Clair, Sombre) et Aide avec la liste complète des "
                               "commandes."),
        ("Position de la souris", "Le bouton <b>M</b> (Alt+M) mémorise la position actuelle de la souris pour les "
                                  "commandes de souris ; « actuelle » affiche la position en continu (voir "
                                  "chapitre 9)."),
        ("Tableau de données", "Les données chargées. Les en-têtes sont les numéros de colonne (à partir de 0), à "
                               "gauche les numéros de ligne (à partir de 1). La ligne sélectionnée est la ligne "
                               "actuelle."),
        ("Codes des touches", "Un clic insère le code dans le script à l’endroit du curseur, p. ex. "
                              "<font name='Mono'>{TAB}</font>. En orange : les touches Maj, Ctrl et Alt."),
        ("Aide des préfixes", "Aperçu des principales commandes."),
        ("Paramètres", "Délai au démarrage, Délai après k, Délai pour F, Essais pour F, Signaler les erreurs "
                       "(voir chapitre 10)."),
        ("Script de commandes", "Éditeur avec numéros de ligne ; les commandes sont mises en couleur. Pendant "
                                "l’exécution, la ligne en cours est surlignée en jaune."),
        ("Journal", "Chaque commande exécutée avec son heure, ainsi que les messages. Peut être effacé et "
                    "enregistré."),
        ("Exécution", "<b>Une ligne</b> (Alt+Z), <b>En boucle</b> (Alt+L), <b>STOP</b> (Alt+S), <b>Enregistrer la "
                      "frappe</b> (chapitre 6), « toujours au premier plan »."),
        ("État", "Ligne/colonne actuelle et nombre de lignes ; « Aller à la ligne » définit la ligne actuelle. Tout "
                 "à droite : Quitter (Alt+B)."),
    ],

    # 4
    "schnell": [
        "<b>Charger le tableau :</b> « Ouvrir le tableau » (fichier texte séparé par des tabulations) ou « Import "
        "Excel ». Si le script contient une ligne <font name='Mono'>'INCLUDE &lt;fichier&gt;</font>, le tableau est "
        "chargé avec lui.",
        "<b>Charger ou écrire le script :</b> « Ouvrir le script » ou saisissez directement dans l’éditeur. "
        "Conservez-le avec « Enregistrer » (Ctrl+S).",
        "<b>Choisir la première ligne :</b> cliquez sur la ligne dans le tableau ou utilisez « Aller à la ligne » "
        "en bas.",
        "<b>Préparer le programme cible :</b> ouvrez le masque de saisie dans le programme cible.",
        "<b>Démarrer :</b> « Une ligne » pour exactement une ligne, ou « En boucle » pour toutes les lignes à partir "
        "de l’actuelle.",
        "Si le script ne contient aucune commande de fenêtre (<font name='Mono'>W</font>, "
        "<font name='Mono'>F</font>, <font name='Mono'>f</font>), les touches vont à la fenêtre au premier plan. "
        "Réglez alors un <b>Délai au démarrage</b> (p. ex. 5 s) et cliquez pendant ce temps dans le programme cible.",
        "<b>Surveiller et annuler au besoin :</b> la ligne en cours est marquée en jaune ; la touche <b>Pause</b> "
        "ou <b>Ctrl+Alt+X</b> arrêtent immédiatement, même si le programme cible est au premier plan.",
    ],
    "schnell_tipp": "Après chaque passage du script, la ligne actuelle avance d’une ligne. On peut donc cliquer "
                    "plusieurs fois sur « Une ligne » pour progresser ligne par ligne.",
    "schnell_ohne": "Si <b>aucun</b> tableau n’est chargé, le script est tout de même exécuté une fois (les "
                    "commandes de colonne renvoient alors des valeurs vides). On peut ainsi rejouer de simples "
                    "suites de touches.",

    # 5
    "daten": [
        "<b>Format :</b> fichier texte, colonnes séparées par des tabulations, jeu de caractères Windows (ANSI). Le "
        "nombre de colonnes est donné par la première ligne non vide. Les lignes vides sont ignorées au chargement.",
        "<b>Import Excel :</b> lit la première feuille d’un fichier <font name='Mono'>.xlsx</font> ou "
        "<font name='Mono'>.xls</font>. Il est ensuite proposé d’enregistrer le tableau en fichier texte à côté du "
        "fichier Excel. Excel n’a pas besoin d’être installé.",
        "Les nombres, dates et valeurs logiques d’Excel sont écrits selon les <b>paramètres régionaux de "
        "Windows</b>, indépendamment de la langue du programme.",
        "Les <b>colonnes</b> sont numérotées à partir de <b>0</b> (première colonne = 0), les <b>lignes</b> à partir "
        "de <b>1</b>.",
        "<b>Modification :</b> double-cliquez (ou F2) sur une cellule, changez la valeur, Entrée. Les tableaux "
        "modifiés sont marqués d’un * ; à la fermeture, le programme demande s’il faut enregistrer.",
        "<b>Ligne actuelle :</b> clic sur une ligne ou « Aller à la ligne ». Un clic sur une cellule définit aussi "
        "la colonne actuelle.",
    ],

    # 6
    "script_1": "Chaque ligne du script est une commande. Le <b>premier caractère</b> détermine la commande, le "
                "reste de la ligne est sa valeur. <b>Les majuscules et minuscules diffèrent</b> : "
                "<font name='Mono'>K</font> et <font name='Mono'>k</font> sont des commandes différentes.",
    "code_einstieg": [
        "'commentaire : cette ligne n'est pas exécutée",
        "fArticle           attendre une fenêtre dont le titre contient 'Article'",
        "S0                 saisir le contenu de la colonne 0",
        "K{TAB}             appuyer sur Tabulation",
        "S1                 saisir le contenu de la colonne 1",
        "K{ENTER}           appuyer sur Entrée",
    ],
    "rechts_erklaerung": "(Les indications de droite ne sont que des explications et ne font pas partie du script.)",
    "script_regeln": [
        "Les lignes vides et les commandes inconnues sont ignorées.",
        "<font name='Mono'>'INCLUDE C:\\chemin\\donnees.txt</font> indique quel tableau appartient au script ; il "
        "est chargé à l’ouverture du script. Un chemin relatif (p. ex. "
        "<font name='Mono'>'INCLUDE donnees.txt</font> ou "
        "<font name='Mono'>'INCLUDE ..\\Donnees\\donnees.txt</font>) part du dossier du script.",
        "Pour les numéros de colonne, de variable, etc. : là où « 2 chiffres » est indiqué, écrivez toujours deux "
        "chiffres, p. ex. <font name='Mono'>A03</font> pour la colonne 3.",
        "Les lettres des commandes sont les mêmes dans toutes les langues ; un script fonctionne quelle que soit la "
        "langue du programme.",
    ],
    "aufz_titel": "Créer un script en enregistrant la frappe",
    "aufz_1": "Au lieu de saisir les touches à la main, vous pouvez enregistrer votre frappe dans le programme "
              "cible. Elle apparaît en direct sous forme de lignes <font name='Mono'>k</font> dans le script.",
    "aufz_schritte": [
        "Placez le curseur dans la ligne du script <b>après</b> laquelle l’enregistrement doit être inséré (s’il est "
        "dans une ligne vide, on commence là).",
        "Cliquez sur <b>Enregistrer la frappe</b>. Pendant le « Délai au démarrage », passez au programme cible. "
        "Sous l’aide des commandes, « Enregistrement en cours » clignote en rouge.",
        "Tapez dans le programme cible comme d’habitude. Chaque touche spéciale (Tab, Entrée, flèches, Début, Fin, "
        "Retour, Suppr, Échap, touches F …) et chaque combinaison Ctrl/Alt termine la ligne du script.",
        "<b>Fin :</b> appuyez trois fois de suite sur <b>Ctrl</b> (ou STOP). Ces appuis sur Ctrl ne sont pas "
        "enregistrés.",
    ],
    "code_aufzeichnung": ["#F*Sans titre – Éditeur", "kDupont{TAB}", "k1{+}2 rue Haute{ENTER}", "k{DOWN}", "k^s"],
    "aufz_2": "La première ligne indique la fenêtre dans laquelle vous avez enregistré. Les lignes commençant par "
              "<font name='Mono'>#</font> sont des commentaires ; si l’on supprime le <font name='Mono'>#</font>, "
              "on obtient une commande <font name='Mono'>F</font> qui attend cette fenêtre lors de l’exécution.",
    "aufz_kasten": "Les clics et les pauses ne sont <b>pas</b> enregistrés. À l’exécution, le « Délai après k » "
                   "s’applique après chaque ligne. Vous pouvez ensuite remplacer les valeurs fixes du script par des "
                   "commandes de colonne (p. ex. <font name='Mono'>S0</font>) et ajouter des commandes de fenêtre.",

    # 7
    "kopf_befehl": ["Commande", "Effet", "Exemple"],
    "bef_tastatur": "Clavier et valeurs du tableau",
    "tab_tastatur": [
        ["K", "Envoyer des touches (codes des touches : voir chapitre 8).", "KBonjour<br/>K{TAB}{TAB}"],
        ["k", "Comme K, suivi de la pause « Délai après k ».", "k{DOWN}"],
        ["S", "Envoyer le contenu d’une colonne de la ligne actuelle. Un « + » du contenu est envoyé comme "
              "caractère.", "S2"],
        ["s", "Comme S, mais sans traitement particulier du « + » (le contenu est lu comme codes de touches).", "s2"],
        ["A", "Envoyer la colonne ; si elle est vide, le texte de remplacement.<br/>"
              "A[colonne, 2 chiffres][texte de remplacement]", "A02vide"],
        ["V", "Envoyer la valeur d’une cellule fixe : V[ligne][colonne], 2 chiffres chacun. La ligne actuelle ne "
              "change pas.", "V0502"],
        ["J", "Envoyer les touches autant de fois que l’indique le nombre de la colonne ; « Délai après k » après "
              "chaque répétition.<br/>J[colonne, 2 chiffres][touches]", "J01{F7}"],
        ["Q", "Affecter un texte à une variable interne (00–99).<br/>Q[n°, 2 chiffres][texte]", "Q03Bonjour"],
        ["D", "Envoyer une variable interne comme saisie clavier.", "D03"],
    ],
    "bef_bedingungen": "Conditions",
    "bedingungen_1": "Structure : <font name='Mono'>commande + colonne (2 chiffres) + relation + valeur</font>. "
                     "Relations : <font name='Mono'>&gt;</font> supérieur, <font name='Mono'>&lt;</font> inférieur, "
                     "<font name='Mono'>=</font> égal, <font name='Mono'>!</font> ou "
                     "<font name='Mono'>&lt;&gt;</font> différent.",
    "tab_bedingungen": [
        ["x", "Comparaison de texte. Si elle n’est pas remplie, <b>le reste du script est sauté pour cette "
              "ligne</b> et l’on passe à la suivante.", "x02&gt;\"\"<br/>x03=CHEM"],
        ["X", "Comme x, mais compare des nombres.", "X02&gt;0.3"],
        ["q", "Comparaison avec une variable interne : q[colonne][relation][n° de variable].", "q02=01"],
        ["y", "Comparaison de texte. Si elle n’est pas remplie, <b>seule la ligne de script suivante</b> est "
              "sautée.", "y03!DIM"],
        ["Y", "Comme y, mais compare des nombres.", "Y04&gt;10"],
    ],
    "bef_fenster": "Fenêtres, programmes, pauses",
    "tab_fenster": [
        ["W / w", "Activer la fenêtre dont le titre contient le texte (sans attendre). S’il n’y en a pas, le script "
                  "s’arrête.", "WCalculatrice"],
        ["F", "Attendre qu’une fenêtre portant <b>exactement</b> ce titre apparaisse et l’activer (paramètres "
              "« Délai/Essais pour F »).", "FCalculatrice"],
        ["f", "Attendre qu’une fenêtre dont le titre <b>contient</b> le texte apparaisse et l’activer.", "falculat"],
        ["C / c", "Attendre que la dernière fenêtre trouvée avec F/f soit refermée.", "C"],
        ["R", "Démarrer un programme.", "Rcalc.exe"],
        ["P / p", "Pause en secondes.", "P0.5"],
    ],
    "bef_ablauf": "Contrôle du déroulement",
    "tab_ablauf": [
        [":", "Étiquette de saut.", ":Cible1"],
        ["G", "Aller à une étiquette.", "GCible1"],
        ["Z", "Définir la ligne actuelle du tableau (Z4) ou avancer (Z+2). Après le passage, on avance d’une ligne "
              "comme toujours.", "Z4<br/>Z+2"],
        ["N", "Arrêt avec un message dès que la ligne actuelle dépasse N.", "N32"],
        ["H / h", "Point d’arrêt : l’exécution s’arrête ici ; la ligne actuelle ne change pas.", "H"],
        ["'", "Commentaire. Cas particulier <font name='Mono'>'INCLUDE &lt;fichier&gt;</font> (voir chapitre 6).",
         "'Essai"],
    ],
    "bef_maus_verweis": "Commandes de souris M et m : voir chapitre 9.",

    # 8
    "tasten_1": "Dans les commandes K, k, J et A, les touches spéciales s’écrivent entre accolades. La notation est "
                "celle de l’ancien programme.",
    "kopf_code": ["Code", "Touche", "Code", "Touche"],
    "tab_codes": [
        ["{ENTER} ou ~", "Entrée", "{TAB}", "Tabulation"],
        ["{ESC}", "Échap", "{BS}", "Retour arrière"],
        ["{DEL}", "Suppr", "{INSERT} / {INS}", "Inser"],
        ["{HOME}", "Début", "{END}", "Fin"],
        ["{PGUP}", "Page précédente", "{PGDN}", "Page suivante"],
        ["{LEFT} {RIGHT}", "Flèche gauche/droite", "{UP} {DOWN}", "Flèche haut/bas"],
        ["{F1} … {F16}", "Touches de fonction", "{LEFT 3}", "Appuyer 3× sur la touche"],
    ],
    "kopf_zeichen": ["Caractère", "Signification", "Exemple"],
    "tab_zeichen": [
        ["+", "Maj pour la touche suivante", "+a → A,  +{TAB} → Maj+Tab"],
        ["^", "Ctrl pour la touche suivante", "^c → Ctrl+C,  ^{F3}"],
        ["%", "Alt pour la touche suivante", "%{F4} → Alt+F4"],
        ["( )", "Groupe : la touche de modification vaut pour plusieurs touches", "+(abc) → ABC"],
        ["{+} {^} {%} {~}", "envoyer le caractère lui-même", "3{+}4 → 3+4"],
        ["{(} {)} {{} {}}", "envoyer parenthèses et accolades comme caractères", "{{}x{}} → {x}"],
    ],
    "tasten_kasten": "Les lettres accentuées et les caractères spéciaux (é, è, ç, €, @ …) sont saisis directement. "
                     "Les caractères absents de la disposition du clavier sont envoyés comme caractères Unicode.",

    # 9
    "tab_maus": [
        ["M", "Clic de souris à la position x/y de l’écran (4 chiffres chacun).", "M0012/0123"],
        ["m", "Double-clic à cette position.", "m0640/0480"],
    ],
    "maus_titel": "<b>Relever une position :</b>",
    "maus_schritte": [
        "HS-Winfiller+ doit être la fenêtre active (p. ex. placez-le à côté du programme cible avec « toujours au "
        "premier plan »).",
        "Amenez le pointeur de la souris sur le point visé dans l’autre programme.",
        "Appuyez sur <b>Alt+M</b> (ou sur le bouton <b>M</b>). La position s’affiche en grand dans la zone de la "
        "souris et dans le journal.",
        "« Insérer la commande M » ajoute une ligne <font name='Mono'>Mxxxx/yyyy</font> au script. Un double-clic "
        "sur la position insère seulement <font name='Mono'>xxxx/yyyy</font> au curseur (p. ex. après un "
        "<font name='Mono'>m</font> tapé à la main).",
    ],
    "maus_kasten": "Les coordonnées sont compatibles avec les scripts de HS_WinFiller 1.x, même avec une mise à "
                   "l’échelle de Windows supérieure à 100 %. Les commandes de souris dépendent toutefois toujours de "
                   "la résolution et de la position des fenêtres ; les commandes clavier sont en général plus fiables.",

    # 10
    "kopf_parameter": ["Paramètre", "Signification", "Défaut"],
    "tab_parameter": [
        ["Délai au démarrage", "Pause en secondes avant la première commande, une fois par clic sur « Une ligne » ou "
                               "« En boucle » (également avant l’enregistrement de la frappe). Le temps de passer au "
                               "programme cible. STOP l’annule.", "0"],
        ["Délai après k", "Pause en secondes après chaque commande k et chaque répétition J.", "0.3"],
        ["Délai pour F", "Pause supplémentaire si la fenêtre d’une commande F n’est toujours pas là après le nombre "
                         "d’essais réglé (et après le double) ; un signal sonore retentit.", "0.5"],
        ["Essais pour F", "Nombre d’essais de recherche (environ 20 ms chacun) jusqu’à la première pause "
                          "supplémentaire. Abandon au triple de ce nombre.", "50"],
        ["Signaler les erreurs", "Si W, F ou f ne trouvent pas la fenêtre, le script s’arrête toujours (aussi en "
                                 "boucle). Case cochée, un message s’affiche en plus ; sinon le motif n’apparaît que "
                                 "dans l’état et le journal.", "non"],
    ],
    "parameter_1": "Les nombres peuvent être saisis avec un point ou une virgule (0.3 ou 0,3). Les valeurs "
                   "s’appliquent à partir de la prochaine exécution.",

    # 11
    "kopf_tasten": ["Touche", "Fonction"],
    "tab_kuerzel": [
        ["Pause  ou  Ctrl+Alt+X", "<b>Arrêt d’urgence</b> : arrête immédiatement, même si un autre programme est au "
                                  "premier plan."],
        ["Alt+S / bouton STOP", "Arrêter (quand HS-Winfiller+ est actif)."],
        ["Alt+Z", "Exécuter une ligne"],
        ["Alt+L", "Exécuter en boucle"],
        ["Alt+M", "Mémoriser la position de la souris"],
        ["Alt+B", "Quitter"],
        ["Ctrl+O / Ctrl+S", "Ouvrir / enregistrer le script"],
    ],
    "abbruch_1": "Après un arrêt, la ligne actuelle avance d’une ligne, comme auparavant. À un point d’arrêt (H), "
                 "elle ne change pas. Le <b>journal</b> affiche chaque commande avec son heure ainsi que des "
                 "messages tels que « Fenêtre introuvable » ; « Enregistrer » le sauvegarde en fichier texte.",

    # 12
    "bsp1_titel": "Reporter des enregistrements dans un masque de saisie",
    "code_bsp1": [
        "'INCLUDE C:\\Donnees\\articles.txt",
        "fGestion des articles",
        "K{ESC}",
        "K^n",
        "fNouvel article",
        "P0.3",
        "S0",
        "K{TAB}{TAB}",
        "S1",
        "K{TAB}",
        "A02---",
        "K^s",
    ],
    "bsp1_text": "Attend la fenêtre de gestion des articles, crée un enregistrement avec Ctrl+N, attend le masque "
                 "« Nouvel article … », saisit les colonnes 0, 1 et 2 (la colonne 2 remplacée par « --- » si elle est "
                 "vide) et enregistre avec Ctrl+S.",
    "bsp2_titel": "Sauter des lignes et bifurquer",
    "code_bsp2": [
        "x05=kg           traiter seulement les lignes avec l'unité 'kg'",
        "S0",
        "K{TAB}",
        "Y03>10           ligne suivante seulement si la colonne 3 > 10",
        "K{F8}",
        "GFin",
        "KJamais exécuté",
        ":Fin",
        "K{ENTER}",
    ],
    "bsp2_text": "(Les indications de droite ne font pas partie du script.)",
    "bsp3_titel": "Simple suite de touches sans tableau",
    "code_bsp3": ["P5", "k2,1{ENTER}", "k{DOWN}", "k{DOWN}", "k2{ENTER}"],
    "bsp3_text": "Sans tableau chargé, le script est exécuté une fois. Avec « Délai au démarrage » à la place de "
                 "<font name='Mono'>P5</font>, on règle la première pause sans modifier le script.",

    # 13
    "kopf_problem": ["Problème", "Cause / remède"],
    "tab_probleme": [
        ["Aucune touche n’arrive dans le programme cible.",
         "Le programme cible n’était pas au premier plan : placez une commande de fenêtre (f/F/W) au début, ou "
         "utilisez le « Délai au démarrage » et cliquez à temps dans le programme cible."],
        ["Message « Impossible d’envoyer les touches ».",
         "Le programme cible s’exécute en administrateur. Lancez aussi HS-Winfiller+ avec « Exécuter en tant "
         "qu’administrateur »."],
        ["Les saisies arrivent dans les mauvais champs ou se perdent.",
         "Le programme cible est trop lent : utilisez k au lieu de K et augmentez le « Délai après k », ou ajoutez "
         "des pauses P, surtout après Entrée et lors des changements de masque."],
        ["« Fenêtre introuvable ».",
         "Vérifiez le titre : F exige le titre exact, f seulement une partie. Augmentez « Essais pour F » si la "
         "fenêtre s’ouvre lentement."],
        ["« Étiquette … introuvable ».", "Chaque G demande une ligne :Nom écrite exactement de la même façon."],
        ["« La dernière ligne du tableau a été traitée ».",
         "La ligne actuelle se trouve après la fin du tableau : redéfinissez-la avec « Aller à la ligne » ou par un "
         "clic dans le tableau."],
        ["Le clic de souris tombe à côté.",
         "Relevez de nouveau la position avec Alt+M ; la position de la fenêtre et la résolution doivent être les "
         "mêmes qu’au relevé."],
    ],

    # 14
    "alt_1": "Les scripts existants continuent de fonctionner. Les erreurs suivantes de l’ancien programme ont été "
             "corrigées :",
    "alt_fehler": [
        "<font name='Mono'>J</font> répète désormais <b>exactement n fois</b> (auparavant n+1), et les touches "
        "commencent correctement après le numéro de colonne à deux chiffres.",
        "<font name='Mono'>Q</font> enregistre correctement le texte qui suit le numéro de variable à deux chiffres.",
        "<font name='Mono'>S</font> envoie <b>chaque</b> « + » d’une cellule comme caractère (auparavant seulement "
        "le premier).",
        "Dans les conditions, <font name='Mono'>&lt;&gt;</font> est reconnu comme « différent », conformément à la "
        "documentation.",
        "<font name='Mono'>f</font> active de façon fiable la fenêtre trouvée.",
        "Le « Délai pour F » est réellement utilisé.",
        "L’enregistrement du tableau n’ajoute plus de colonne vide.",
    ],
    "alt_2": "Le paramètre de démarrage <font name='Mono'>-min</font> a été supprimé. Parmi les nouveautés : "
             "enregistrement de la frappe, arrêt d’urgence au clavier, journal, mise en évidence de la ligne en "
             "cours, import Excel <font name='Mono'>.xlsx</font>, « Délai au démarrage », apparence claire/sombre, "
             "interface en quatre langues, davantage de touches de fonction dans les codes des touches et prise en "
             "charge des hautes résolutions d’écran.",
}
