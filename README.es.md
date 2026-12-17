# HS-Winfiller+

[English](README.md) · [Deutsch](README.de.md) · **Español** · [Français](README.fr.md)

**Reproductor de macros de teclado para Windows.** HS-Winfiller+ introduce automáticamente los datos de una tabla en los formularios de otros programas de Windows. Escribe los valores como si hubiera una persona ante el teclado. Lo controla un sencillo script de órdenes (`.fil`) que se ejecuta una vez por cada fila de la tabla.

![Ventana principal](docs/img/hauptfenster_es.png)

## Funciones

- Tabla de datos como archivo de texto separado por tabuladores o importada de Excel (`.xlsx`/`.xls`, no es necesario tener Excel instalado)
- Lenguaje de script por líneas: enviar teclas y teclas especiales, escribir el contenido de columnas, esperar ventanas, clics del ratón, condiciones, saltos, variables
- Grabación del teclado como script
- Editor con resaltado de sintaxis, indicación de la línea en ejecución y registro
- Interfaz en español, inglés, alemán y francés: en el primer inicio sigue el idioma de Windows y se puede cambiar en cualquier momento (botón del globo terráqueo)
- Parada de emergencia en cualquier momento con la tecla **Pausa** o **Ctrl+Alt+X**
- Portátil: un único EXE, sin instalación
- Sucesor de HS_WinFiller 1.x (VB6); los scripts y archivos de datos existentes siguen funcionando

## Ejemplo

```
'INCLUDE Ejemplo.txt
fGestión de artículos
S0
K{TAB}
S1
K{ENTER}
```

Espera una ventana cuyo título contenga «Gestión de artículos», escribe la columna 0, pulsa el tabulador, escribe la columna 1 y pulsa Intro. Esto se repite para cada fila de la tabla.

Todas las órdenes están descritas en el [manual (PDF)](docs/HS-Winfiller+_Guia.pdf) y en el programa, en «Ayuda». El manual también está disponible en [inglés](docs/HS-Winfiller+_Manual.pdf), [alemán](docs/HS-Winfiller+_Anleitung.pdf) y [francés](docs/HS-Winfiller+_Guide.pdf).

## Compilación

Requisitos: Windows 10/11 y el [SDK de .NET 10](https://dotnet.microsoft.com/download).

```
dotnet test                                                        # compilar y ejecutar las pruebas
dotnet run --project src/HsWinFiller.App -- tools/Ejemplo.fil      # iniciar desde el código fuente
dotnet publish src/HsWinFiller.App -c Release -r win-x64 -o publish   # EXE portátil
```

El archivo publicado `publish/HS-WinfillerPlus.exe` se renombra como `HS-Winfiller+.exe` para distribuirlo.

## Estructura

| Proyecto | Contenido |
|---|---|
| `src/HsWinFiller.Core` | Analizador e intérprete de scripts, tabla de datos, importación de Excel, grabación, textos traducidos; sin interfaz ni acceso a Win32 |
| `src/HsWinFiller.Windows` | Teclado, ratón, ventanas, enlace de teclado y ajustes mediante Win32 |
| `src/HsWinFiller.App` | Interfaz WPF (WPF-UI, AvalonEdit, CommunityToolkit.Mvvm) |
| `tests/HsWinFiller.Tests` | Pruebas xUnit del núcleo |
| `tools/` | Scripts de ejemplo, generación de los manuales, capturas de pantalla e icono |

## Code signing policy

Free code signing provided by [SignPath.io](https://about.signpath.io), certificate by [SignPath Foundation](https://signpath.org).

- Committers and reviewers: [Kassi65](https://github.com/Kassi65)
- Approvers: [Kassi65](https://github.com/Kassi65)

El programa se compila desde este repositorio con GitHub Actions ([release.yml](.github/workflows/release.yml)) y se firma a través de SignPath; cada firma se aprueba manualmente.

Privacidad: el programa no transmite ninguna información a otros sistemas de la red, salvo que lo solicite expresamente el usuario o la persona que lo instala o maneja. (Original: «This program will not transfer any information to other networked systems unless specifically requested by the user or the person installing or operating it.»)

## Licencia

[MIT](LICENSE) © 2000–2026 HubeSoft

Página del programa: [hubesoft.de/projekte/hs-winfiller-plus](https://hubesoft.de/projekte/hs-winfiller-plus/)
