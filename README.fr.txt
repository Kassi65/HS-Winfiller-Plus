HS-Winfiller+  –  Lecteur de macros clavier
Version 4.2.0                                 © HubeSoft 2000-2026
====================================================================
English: README.txt   Deutsch: README.de.txt   Español: README.es.txt

QU'EST-CE QUE C'EST ?
HS-Winfiller+ saisit automatiquement les données d'un tableau séparé par
des tabulations (ou d'un fichier Excel) dans les masques de saisie
d'autres programmes Windows. Il est piloté par un script de commandes
(*.fil) exécuté une fois pour chaque ligne du tableau.
Successeur de HS_WinFiller 1.x : les scripts .fil et les fichiers de
données existants continuent de fonctionner sans changement.

FICHIERS
  HS-Winfiller+.exe              le programme (portable, un seul fichier)
  HS-Winfiller+_Guide.pdf        manuel détaillé avec toutes les commandes
  HS-Winfiller+_Manual.pdf       le même manuel en anglais
  HS-Winfiller+_Anleitung.pdf    ... en allemand
  HS-Winfiller+_Guia.pdf         ... en espagnol
  README.fr.txt                  ce fichier
  README.txt, README.de.txt, README.es.txt   anglais, allemand, espagnol

CONFIGURATION REQUISE
  Windows 10 ou 11, 64 bits. Aucune installation, ni .NET, ni runtime VB.
  Copiez l'EXE dans un dossier quelconque et lancez-le.

PRISE EN MAIN
  1. "Ouvrir le tableau" (.txt/.dat à tabulations) ou "Import Excel".
  2. "Ouvrir le script" (.fil) ou écrivez le script dans l'éditeur.
  3. Cliquez sur la première ligne du tableau.
  4. Cliquez sur "Une ligne" (une ligne) ou "En boucle" (toutes les lignes).
     Si le script n'a pas de commande de fenêtre (W/F/f), réglez un
     "Délai au démarrage" et passez pendant ce temps au programme cible.

ENREGISTREMENT DE LA FRAPPE
  "Enregistrer la frappe" écrit dans le script, sous forme de lignes k,
  ce que vous tapez dans le programme cible (après la ligne du curseur).
  Le "Délai au démarrage" s'applique d'abord. La première ligne note en
  commentaire le titre de la fenêtre, p. ex. #F*Sans titre – Éditeur.
  Chaque touche spéciale (Tab, Entrée, flèches, Début, Fin, Retour,
  touches F ...) et chaque combinaison Ctrl/Alt commence une nouvelle
  ligne, p. ex. kDupont{TAB}. Les clics et les pauses ne sont pas
  enregistrés. Fin : appuyez 3 fois de suite sur Ctrl, ou STOP.

ARRÊT D'URGENCE
  Touche PAUSE  ou  Ctrl+Alt+X   (même si un autre programme est au
  premier plan), ainsi que le bouton STOP ou Alt+S.

RACCOURCIS CLAVIER
  Alt+Z  Une ligne        Alt+L  En boucle         Alt+M  Mémoriser la souris
  Alt+B  Quitter          Ctrl+O Ouvrir le script  Ctrl+S Enregistrer le script

LANGUE
  Français, anglais, allemand, espagnol. Au premier démarrage, la langue
  d'affichage de Windows est utilisée (sinon l'anglais). On en change avec
  le bouton globe en haut à droite. Pour un seul démarrage :
  HS-Winfiller+.exe /lang:fr  (ou en, de, es)
  Les nombres et dates importés d'Excel suivent les paramètres régionaux
  de Windows et non la langue du programme.

RÉGLAGES
  Enregistrés à la fermeture dans le registre sous
  HKEY_CURRENT_USER\Software\HS-Winfiller+

REMARQUES
  - Si le programme cible s'exécute en administrateur, lancez aussi
    HS-Winfiller+ avec "Exécuter en tant qu'administrateur".
  - Si l'Explorateur montre encore l'ancienne icône, renommez ou déplacez
    l'EXE (Windows met les icônes en cache).
  - Toutes les commandes : bouton "Aide" du programme ou le manuel.
