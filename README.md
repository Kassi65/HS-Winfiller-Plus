# HS-Winfiller+

**English** · [Deutsch](README.de.md) · [Español](README.es.md) · [Français](README.fr.md)

**Keyboard macro player for Windows.** HS-Winfiller+ automatically enters data from a table into the input forms of other Windows programs. It types the values as if someone were sitting at the keyboard. It is controlled by a simple command script (`.fil`) that is processed once for every table row.

![Main window](docs/img/hauptfenster_en.png)

## Features

- Data table as a tab-separated text file or Excel import (`.xlsx`/`.xls`, Excel does not have to be installed)
- Line-based script language: send keys and special keys, type column contents, wait for windows, mouse clicks, conditions, jumps, variables
- Record keyboard input as a script
- Editor with syntax highlighting, display of the running line, and a log
- User interface in English, German, Spanish and French: follows the Windows language on the first start and can be switched at any time (globe button)
- Emergency stop at any time with the **Pause** key or **Ctrl+Alt+X**
- Portable: a single EXE, no installation
- Successor of HS_WinFiller 1.x (VB6); existing scripts and data files keep working

## Example

```
'INCLUDE Example.txt
fItem management
S0
K{TAB}
S1
K{ENTER}
```

Waits for a window whose title contains “Item management”, types column 0, presses Tab, types column 1 and presses Enter. This happens for every row of the table.

All commands are described in the [manual (PDF)](docs/HS-Winfiller+_Manual.pdf) and in the program under “Help”. The manual is also available in [German](docs/HS-Winfiller+_Anleitung.pdf), [Spanish](docs/HS-Winfiller+_Guia.pdf) and [French](docs/HS-Winfiller+_Guide.pdf).

## Building

Requirements: Windows 10/11 and the [.NET 10 SDK](https://dotnet.microsoft.com/download).

```
dotnet test                                                        # build and run the tests
dotnet run --project src/HsWinFiller.App -- tools/Example.fil      # run from source
dotnet publish src/HsWinFiller.App -c Release -r win-x64 -o publish   # portable EXE
```

The published file `publish/HS-WinfillerPlus.exe` is renamed to `HS-Winfiller+.exe` for distribution.

## Structure

| Project | Contents |
|---|---|
| `src/HsWinFiller.Core` | Script parser and interpreter, data table, Excel import, recording, translated texts; no user interface and no Win32 access |
| `src/HsWinFiller.Windows` | Keyboard, mouse, windows, keyboard hook and settings via Win32 |
| `src/HsWinFiller.App` | WPF user interface (WPF-UI, AvalonEdit, CommunityToolkit.Mvvm) |
| `tests/HsWinFiller.Tests` | xUnit tests for the core |
| `tools/` | Example scripts, generation of the manuals, screenshots and icon |

## Code signing policy

Free code signing provided by [SignPath.io](https://about.signpath.io), certificate by [SignPath Foundation](https://signpath.org).

- Committers and reviewers: [Kassi65](https://github.com/Kassi65)
- Approvers: [Kassi65](https://github.com/Kassi65)

The program is built from this repository by GitHub Actions ([release.yml](.github/workflows/release.yml)) and signed through SignPath; every signing request is approved manually.

Privacy policy: This program will not transfer any information to other networked systems unless specifically requested by the user or the person installing or operating it.

## Licence

[MIT](LICENSE) © 2000–2026 HubeSoft

Program page: [hubesoft.de/projekte/hs-winfiller-plus](https://hubesoft.de/projekte/hs-winfiller-plus/)
