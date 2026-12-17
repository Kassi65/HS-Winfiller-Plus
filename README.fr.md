# HS-Winfiller+

[English](README.md) · [Deutsch](README.de.md) · [Español](README.es.md) · **Français**

**Lecteur de macros clavier pour Windows.** HS-Winfiller+ saisit automatiquement les données d’un tableau dans les masques de saisie d’autres programmes Windows. Il tape les valeurs comme si quelqu’un était au clavier. Il est piloté par un script de commandes simple (`.fil`) exécuté une fois pour chaque ligne du tableau.

![Fenêtre principale](docs/img/hauptfenster_fr.png)

## Fonctions

- Tableau de données en fichier texte séparé par des tabulations ou importé d’Excel (`.xlsx`/`.xls`, Excel n’a pas besoin d’être installé)
- Langage de script ligne par ligne : envoyer des touches et des touches spéciales, saisir le contenu de colonnes, attendre des fenêtres, clics de souris, conditions, sauts, variables
- Enregistrement de la frappe sous forme de script
- Éditeur avec coloration syntaxique, affichage de la ligne en cours et journal
- Interface en français, anglais, allemand et espagnol : suit la langue de Windows au premier démarrage et se change à tout moment (bouton globe)
- Arrêt d’urgence à tout moment avec la touche **Pause** ou **Ctrl+Alt+X**
- Portable : un seul EXE, sans installation
- Successeur de HS_WinFiller 1.x (VB6) ; les scripts et fichiers de données existants continuent de fonctionner

## Exemple

```
'INCLUDE Exemple.txt
fGestion des articles
S0
K{TAB}
S1
K{ENTER}
```

Attend une fenêtre dont le titre contient « Gestion des articles », saisit la colonne 0, appuie sur Tab, saisit la colonne 1 et appuie sur Entrée. Cela se répète pour chaque ligne du tableau.

Toutes les commandes sont décrites dans le [manuel (PDF)](docs/HS-Winfiller+_Guide.pdf) et dans le programme sous « Aide ». Le manuel existe aussi en [anglais](docs/HS-Winfiller+_Manual.pdf), [allemand](docs/HS-Winfiller+_Anleitung.pdf) et [espagnol](docs/HS-Winfiller+_Guia.pdf).

## Compilation

Prérequis : Windows 10/11 et le [SDK .NET 10](https://dotnet.microsoft.com/download).

```
dotnet test                                                        # compiler et lancer les tests
dotnet run --project src/HsWinFiller.App -- tools/Exemple.fil      # lancer depuis les sources
dotnet publish src/HsWinFiller.App -c Release -r win-x64 -o publish   # EXE portable
```

Le fichier publié `publish/HS-WinfillerPlus.exe` est renommé en `HS-Winfiller+.exe` pour la distribution.

## Structure

| Projet | Contenu |
|---|---|
| `src/HsWinFiller.Core` | Analyseur et interpréteur de scripts, tableau de données, import Excel, enregistrement de la frappe, textes traduits ; sans interface ni accès Win32 |
| `src/HsWinFiller.Windows` | Clavier, souris, fenêtres, hook clavier et réglages via Win32 |
| `src/HsWinFiller.App` | Interface WPF (WPF-UI, AvalonEdit, CommunityToolkit.Mvvm) |
| `tests/HsWinFiller.Tests` | Tests xUnit du noyau |
| `tools/` | Scripts d’exemple, génération des manuels, captures d’écran et icône |

## Code signing policy

Free code signing provided by [SignPath.io](https://about.signpath.io), certificate by [SignPath Foundation](https://signpath.org).

- Committers and reviewers: [Kassi65](https://github.com/Kassi65)
- Approvers: [Kassi65](https://github.com/Kassi65)

Le programme est compilé depuis ce dépôt par GitHub Actions ([release.yml](.github/workflows/release.yml)) et signé via SignPath ; chaque signature est approuvée manuellement.

Confidentialité : le programme ne transmet aucune information à d’autres systèmes du réseau, sauf demande expresse de l’utilisateur ou de la personne qui l’installe ou l’utilise. (Original : « This program will not transfer any information to other networked systems unless specifically requested by the user or the person installing or operating it. »)

## Licence

[MIT](LICENSE) © 2000–2026 HubeSoft

Page du programme : [hubesoft.de/projekte/hs-winfiller-plus](https://hubesoft.de/projekte/hs-winfiller-plus/)
