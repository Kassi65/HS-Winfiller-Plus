"""Texte der Anleitung: Spanisch."""

T = {
    "datei": "HS-Winfiller+_Guia.pdf",
    "titel": "Manual de usuario",
    "untertitel": "Reproductor de macros de teclado",
    "seite": "Página",
    "inhalt": "Índice",
    "tipp": "Consejo",
    "hinweis": "Nota",
    "kapitel": [
        "¿Qué es HS-Winfiller+?", "Inicio y ajustes", "La ventana principal", "Primeros pasos: ejecutar un script",
        "La tabla de datos", "El script de órdenes", "Lista de órdenes", "Códigos de teclas", "Órdenes de ratón",
        "Parámetros (esperas)", "Cancelar, atajos de teclado, registro", "Ejemplos",
        "Consejos y solución de problemas", "Diferencias con la versión 1.x",
    ],

    # 1
    "was_1": "HS-Winfiller+ traslada automáticamente los datos de una tabla a los formularios de otros programas de "
             "Windows, por ejemplo una gestión de artículos o de clientes. Escribe los valores como si hubiera una "
             "persona ante el teclado: contenido del campo, tabulador, siguiente contenido, Intro …",
    "was_2": "Dos archivos controlan el proceso:",
    "was_dateien": [
        "<b>Tabla de datos</b>: un archivo de texto separado por tabuladores (<font name='Mono'>.txt</font> o "
        "<font name='Mono'>.dat</font>), p. ej. guardado desde Excel como «Texto (delimitado por tabulaciones)», o "
        "un archivo de Excel importado directamente. Cada fila es un registro.",
        "<b>Script de órdenes</b> (<font name='Mono'>.fil</font>): define línea por línea lo que se introduce: qué "
        "columna, qué teclas, qué ventana hay que esperar, etc.",
    ],
    "was_3": "El script se ejecuta de arriba abajo <b>una vez por cada fila de la tabla</b>: para una sola fila "
             "(«Una fila») o automáticamente para todas las siguientes («En bucle»).",
    "was_kasten": "HS-Winfiller+ es el sucesor del programa VB6 <b>HS_WinFiller 1.x</b>. Los scripts "
                  "<font name='Mono'>.fil</font> y los archivos de datos existentes se pueden seguir usando sin "
                  "cambios.",

    # 2
    "start": [
        "El programa es un único archivo, <font name='Mono'>HS-Winfiller+.exe</font>. No hace falta instalarlo: "
        "cópielo en cualquier carpeta e inícielo con doble clic.",
        "Requisito: Windows 10 u 11 (64 bits). No se necesita ningún otro software (.NET, runtime de VB, OCX).",
        "<b>Idioma:</b> español, inglés, alemán y francés. En el primer inicio se usa el idioma de Windows (inglés "
        "si es otro). Se cambia con el botón del <b>globo terráqueo</b>, arriba a la derecha; la ventana cambia al "
        "momento. «Como Windows» vuelve a seguir el idioma de Windows.",
        "Al iniciar se cargan automáticamente el último script y la última tabla de datos utilizados.",
        "Opcionalmente se puede indicar un script al iniciar: "
        "<font name='Mono'>HS-Winfiller+.exe \"C:\\Scripts\\Ejemplo.fil\"</font>. Con "
        "<font name='Mono'>/lang:es</font>, <font name='Mono'>en</font>, <font name='Mono'>de</font> o "
        "<font name='Mono'>fr</font> se fija el idioma solo para ese inicio.",
        "Todos los ajustes (esperas, últimos archivos, idioma, apariencia, «siempre visible») se guardan al salir "
        "en el registro, en <font name='Mono'>HKEY_CURRENT_USER\\Software\\HS-Winfiller+</font>.",
        "En el primer inicio, HS-Winfiller+ adopta los últimos archivos usados en el antiguo programa "
        "HS_WinFiller 1.x, si existen.",
    ],

    # 3
    "kopf_bereiche": ["N.º", "Zona", "Función"],
    "bereiche": [
        ("Barra de órdenes", "Abrir/guardar script, abrir/guardar tabla, importar Excel. A la derecha: idioma (globo), "
                             "apariencia (Sistema, Claro, Oscuro) y Ayuda con la lista completa de órdenes."),
        ("Posición del ratón", "El botón <b>M</b> (Alt+M) guarda la posición actual del ratón para las órdenes de "
                               "ratón; «actual» muestra la posición continuamente (véase el capítulo 9)."),
        ("Tabla de datos", "Los datos cargados. Los encabezados son los números de columna (desde 0); a la izquierda, "
                           "los números de fila (desde 1). La fila marcada es la fila actual."),
        ("Códigos de teclas", "Un clic inserta el código en el script en la posición del cursor, p. ej. "
                              "<font name='Mono'>{TAB}</font>. En naranja: las teclas Mayús, Ctrl y Alt."),
        ("Ayuda de prefijos", "Resumen de las órdenes más importantes."),
        ("Parámetros", "Espera al iniciar, Espera tras k, Espera para F, Intentos para F, Avisar de errores "
                       "(véase el capítulo 10)."),
        ("Script de órdenes", "Editor con números de línea; las órdenes aparecen resaltadas en color. Durante la "
                              "ejecución, la línea actual tiene fondo amarillo."),
        ("Registro", "Cada orden ejecutada con su hora, además de los mensajes. Se puede borrar y guardar."),
        ("Ejecutar", "<b>Una fila</b> (Alt+Z), <b>En bucle</b> (Alt+L), <b>STOP</b> (Alt+S), <b>Grabar</b> "
                     "(capítulo 6), «siempre visible»."),
        ("Estado", "Fila/columna actual y número de filas; «Ir a la fila» fija la fila actual. A la derecha del "
                   "todo: Salir (Alt+B)."),
    ],

    # 4
    "schnell": [
        "<b>Cargar la tabla de datos:</b> «Abrir tabla» (archivo de texto separado por tabuladores) o «Importar "
        "Excel». Si el script contiene una línea <font name='Mono'>'INCLUDE &lt;archivo&gt;</font>, la tabla se "
        "carga junto con él.",
        "<b>Cargar o escribir el script:</b> «Abrir script» o escriba directamente en el editor. Consérvelo con "
        "«Guardar» (Ctrl+S).",
        "<b>Elegir la primera fila:</b> haga clic en la fila de la tabla o use «Ir a la fila», abajo.",
        "<b>Preparar el programa de destino:</b> abra el formulario en el programa de destino.",
        "<b>Iniciar:</b> «Una fila» para exactamente una fila, o «En bucle» para todas las filas a partir de la "
        "actual.",
        "Si el script no tiene ninguna orden de ventana (<font name='Mono'>W</font>, <font name='Mono'>F</font>, "
        "<font name='Mono'>f</font>), las teclas van a la ventana que esté en primer plano. En ese caso fije una "
        "<b>Espera al iniciar</b> (p. ej. 5 s) y haga clic en el programa de destino durante ese tiempo.",
        "<b>Observar y cancelar si hace falta:</b> la línea actual del script está marcada en amarillo; la tecla "
        "<b>Pausa</b> o <b>Ctrl+Alt+X</b> detienen al instante, aunque el programa de destino esté en primer "
        "plano.",
    ],
    "schnell_tipp": "Después de cada pasada del script, la fila actual avanza una fila. Así puede pulsar «Una fila» "
                    "repetidamente para avanzar fila por fila.",
    "schnell_ohne": "Si <b>no</b> hay ninguna tabla cargada, el script se ejecuta igualmente una vez (las órdenes "
                    "de columna devuelven valores vacíos). Así también se pueden reproducir simples secuencias de "
                    "teclas.",

    # 5
    "daten": [
        "<b>Formato:</b> archivo de texto, columnas separadas por tabuladores, juego de caracteres de Windows "
        "(ANSI). El número de columnas lo fija la primera línea no vacía. Las líneas vacías se omiten al cargar.",
        "<b>Importar Excel:</b> lee la primera hoja de un archivo <font name='Mono'>.xlsx</font> o "
        "<font name='Mono'>.xls</font>. Después se ofrece guardar la tabla como archivo de texto junto al archivo "
        "de Excel. No es necesario tener Excel instalado.",
        "Los números, fechas y valores lógicos de Excel se escriben según la <b>configuración regional de "
        "Windows</b>, con independencia del idioma del programa.",
        "Las <b>columnas</b> se cuentan desde <b>0</b> (primera columna = 0) y las <b>filas</b> desde <b>1</b>.",
        "<b>Editar:</b> doble clic (o F2) en una celda, cambie el valor y pulse Intro. Las tablas modificadas se "
        "marcan con *; al salir se pregunta si desea guardar.",
        "<b>Fila actual:</b> clic en una fila o «Ir a la fila». Un clic en una celda fija también la columna "
        "actual.",
    ],

    # 6
    "script_1": "Cada línea del script es una orden. El <b>primer carácter</b> determina la orden y el resto de la "
                "línea es su valor. <b>Se distinguen mayúsculas y minúsculas</b>: <font name='Mono'>K</font> y "
                "<font name='Mono'>k</font> son órdenes distintas.",
    "code_einstieg": [
        "'comentario: esta línea no se ejecuta",
        "fArtículo          esperar una ventana cuyo título contenga 'Artículo'",
        "S0                 escribir el contenido de la columna 0",
        "K{TAB}             pulsar el tabulador",
        "S1                 escribir el contenido de la columna 1",
        "K{ENTER}           pulsar Intro",
    ],
    "rechts_erklaerung": "(Las notas de la derecha son solo explicaciones y no forman parte del script.)",
    "script_regeln": [
        "Las líneas vacías y las órdenes desconocidas se omiten.",
        "<font name='Mono'>'INCLUDE C:\\ruta\\datos.txt</font> indica qué tabla de datos pertenece al script; se "
        "carga al abrir el script. Una ruta relativa (p. ej. <font name='Mono'>'INCLUDE datos.txt</font> o "
        "<font name='Mono'>'INCLUDE ..\\Datos\\datos.txt</font>) parte de la carpeta del script.",
        "Para números de columna, de variable, etc.: donde se indica «2 cifras», escriba siempre dos, p. ej. "
        "<font name='Mono'>A03</font> para la columna 3.",
        "Las letras de las órdenes son iguales en todos los idiomas; un script funciona sea cual sea el idioma del "
        "programa.",
    ],
    "aufz_titel": "Crear un script grabando",
    "aufz_1": "En lugar de escribir las teclas a mano, puede grabar lo que teclea en el programa de destino. Aparece "
              "en directo como líneas <font name='Mono'>k</font> en el script.",
    "aufz_schritte": [
        "Coloque el cursor en la línea del script <b>después</b> de la cual debe insertarse la grabación (si está en "
        "una línea vacía, se empieza allí).",
        "Pulse <b>Grabar</b>. Durante la «Espera al iniciar», cambie al programa de destino. Bajo la ayuda de "
        "órdenes aparece «Grabando» parpadeando en rojo.",
        "Teclee en el programa de destino como siempre. Cada tecla especial (Tab, Intro, flechas, Inicio, Fin, "
        "Retroceso, Supr, Esc, teclas F …) y cada combinación con Ctrl/Alt cierra la línea del script.",
        "<b>Fin:</b> pulse <b>Ctrl</b> tres veces seguidas (o STOP). Esas pulsaciones de Ctrl no se graban.",
    ],
    "code_aufzeichnung": ["#F*Sin título – Editor", "kGarcía{TAB}", "kCalle Mayor 1{+}2{ENTER}", "k{DOWN}", "k^s"],
    "aufz_2": "La primera línea indica la ventana en la que se grabó. Las líneas que empiezan por "
              "<font name='Mono'>#</font> son comentarios; si borra el <font name='Mono'>#</font>, se convierte en "
              "una orden <font name='Mono'>F</font> que espera esa ventana al reproducir.",
    "aufz_kasten": "Los clics y las pausas <b>no</b> se graban. Al reproducir se aplica la «Espera tras k» después "
                   "de cada línea. Luego puede sustituir valores fijos del script por órdenes de columna (p. ej. "
                   "<font name='Mono'>S0</font>) y añadir órdenes de ventana.",

    # 7
    "kopf_befehl": ["Orden", "Efecto", "Ejemplo"],
    "bef_tastatur": "Teclado y valores de la tabla",
    "tab_tastatur": [
        ["K", "Enviar teclas (códigos de teclas: véase el capítulo 8).", "KHola mundo<br/>K{TAB}{TAB}"],
        ["k", "Como K, seguido de la pausa «Espera tras k».", "k{DOWN}"],
        ["S", "Enviar el contenido de una columna de la fila actual. Un «+» del contenido se envía como carácter.",
         "S2"],
        ["s", "Como S, pero sin tratamiento especial del «+» (el contenido se lee como códigos de teclas).", "s2"],
        ["A", "Enviar la columna; si está vacía, el texto alternativo.<br/>A[columna, 2 cifras][texto alternativo]",
         "A02vacía"],
        ["V", "Enviar el valor de una celda fija: V[fila][columna], 2 cifras cada una. La fila actual no cambia.",
         "V0502"],
        ["J", "Enviar las teclas tantas veces como indique el número de la columna; «Espera tras k» después de cada "
              "repetición.<br/>J[columna, 2 cifras][teclas]", "J01{F7}"],
        ["Q", "Asignar un texto a una variable interna (00–99).<br/>Q[n.º, 2 cifras][texto]", "Q03Hola"],
        ["D", "Enviar una variable interna como pulsaciones.", "D03"],
    ],
    "bef_bedingungen": "Condiciones",
    "bedingungen_1": "Estructura: <font name='Mono'>orden + columna (2 cifras) + relación + valor</font>. "
                     "Relaciones: <font name='Mono'>&gt;</font> mayor, <font name='Mono'>&lt;</font> menor, "
                     "<font name='Mono'>=</font> igual, <font name='Mono'>!</font> o "
                     "<font name='Mono'>&lt;&gt;</font> distinto.",
    "tab_bedingungen": [
        ["x", "Comparación de texto. Si no se cumple, <b>se omite el resto del script para esta fila</b> y se "
              "continúa con la siguiente.", "x02&gt;\"\"<br/>x03=CHEM"],
        ["X", "Como x, pero compara números.", "X02&gt;0.3"],
        ["q", "Comparación con una variable interna: q[columna][relación][n.º de variable].", "q02=01"],
        ["y", "Comparación de texto. Si no se cumple, <b>solo se omite la línea siguiente</b> del script.", "y03!DIM"],
        ["Y", "Como y, pero compara números.", "Y04&gt;10"],
    ],
    "bef_fenster": "Ventanas, programas y pausas",
    "tab_fenster": [
        ["W / w", "Dar el foco a la ventana cuyo título contenga el texto (sin esperar). Si no existe tal ventana, el "
                  "script se detiene.", "WCalculadora"],
        ["F", "Esperar a que aparezca una ventana con <b>exactamente</b> ese título y activarla (parámetros «Espera/"
              "Intentos para F»).", "FCalculadora"],
        ["f", "Esperar a que aparezca una ventana cuyo título <b>contenga</b> el texto y activarla.", "falculad"],
        ["C / c", "Esperar a que se cierre la última ventana encontrada con F/f.", "C"],
        ["R", "Iniciar un programa.", "Rcalc.exe"],
        ["P / p", "Pausa en segundos.", "P0.5"],
    ],
    "bef_ablauf": "Control del flujo",
    "tab_ablauf": [
        [":", "Etiqueta de salto.", ":Destino1"],
        ["G", "Ir a una etiqueta.", "GDestino1"],
        ["Z", "Fijar la fila actual de la tabla (Z4) o avanzar (Z+2). Tras la pasada se avanza una fila, como "
              "siempre.", "Z4<br/>Z+2"],
        ["N", "Cancelar con un mensaje en cuanto la fila actual sea mayor que N.", "N32"],
        ["H / h", "Punto de parada: la ejecución se detiene aquí; la fila actual no avanza.", "H"],
        ["'", "Comentario. Caso especial <font name='Mono'>'INCLUDE &lt;archivo&gt;</font> (véase el capítulo 6).",
         "'Prueba"],
    ],
    "bef_maus_verweis": "Órdenes de ratón M y m: véase el capítulo 9.",

    # 8
    "tasten_1": "En las órdenes K, k, J y A, las teclas especiales se escriben entre llaves. La notación es la misma "
                "que en el programa anterior.",
    "kopf_code": ["Código", "Tecla", "Código", "Tecla"],
    "tab_codes": [
        ["{ENTER} o ~", "Intro", "{TAB}", "Tabulador"],
        ["{ESC}", "Escape", "{BS}", "Retroceso"],
        ["{DEL}", "Supr", "{INSERT} / {INS}", "Insert"],
        ["{HOME}", "Inicio", "{END}", "Fin"],
        ["{PGUP}", "RePág", "{PGDN}", "AvPág"],
        ["{LEFT} {RIGHT}", "Flecha izq./der.", "{UP} {DOWN}", "Flecha arriba/abajo"],
        ["{F1} … {F16}", "Teclas de función", "{LEFT 3}", "Pulsar la tecla 3×"],
    ],
    "kopf_zeichen": ["Carácter", "Significado", "Ejemplo"],
    "tab_zeichen": [
        ["+", "Mayús para la siguiente tecla", "+a → A,  +{TAB} → Mayús+Tab"],
        ["^", "Ctrl para la siguiente tecla", "^c → Ctrl+C,  ^{F3}"],
        ["%", "Alt para la siguiente tecla", "%{F4} → Alt+F4"],
        ["( )", "Grupo: la tecla modificadora vale para varias teclas", "+(abc) → ABC"],
        ["{+} {^} {%} {~}", "enviar el propio carácter", "3{+}4 → 3+4"],
        ["{(} {)} {{} {}}", "enviar paréntesis y llaves como caracteres", "{{}x{}} → {x}"],
    ],
    "tasten_kasten": "Las letras acentuadas y los caracteres especiales (á, ñ, ü, ¿, €, @ …) se escriben "
                     "directamente. Los caracteres que no existen en la distribución del teclado se envían como "
                     "caracteres Unicode.",

    # 9
    "tab_maus": [
        ["M", "Clic del ratón en la posición x/y de la pantalla (4 cifras cada una).", "M0012/0123"],
        ["m", "Doble clic en la posición.", "m0640/0480"],
    ],
    "maus_titel": "<b>Obtener una posición:</b>",
    "maus_schritte": [
        "HS-Winfiller+ debe ser la ventana activa (p. ej. colóquelo junto al programa de destino con «siempre "
        "visible»).",
        "Mueva el puntero del ratón al punto deseado del otro programa.",
        "Pulse <b>Alt+M</b> (o el botón <b>M</b>). La posición aparece en grande en la zona del ratón y en el "
        "registro.",
        "«Insertar orden M» añade una línea <font name='Mono'>Mxxxx/yyyy</font> al script. Un doble clic en la "
        "posición inserta solo <font name='Mono'>xxxx/yyyy</font> en el cursor (p. ej. detrás de una "
        "<font name='Mono'>m</font> escrita por usted).",
    ],
    "maus_kasten": "Las coordenadas son compatibles con los scripts de HS_WinFiller 1.x, también con un escalado de "
                   "Windows superior al 100 %. Pero las órdenes de ratón dependen siempre de la resolución y de la "
                   "posición de las ventanas; las órdenes de teclado suelen ser más fiables.",

    # 10
    "kopf_parameter": ["Parámetro", "Significado", "Predet."],
    "tab_parameter": [
        ["Espera al iniciar", "Pausa en segundos antes de la primera orden, una vez por cada clic en «Una fila» o "
                              "«En bucle» (también antes de grabar). Tiempo para cambiar al programa de destino. Se "
                              "cancela con STOP.", "0"],
        ["Espera tras k", "Pausa en segundos después de cada orden k y de cada repetición J.", "0.3"],
        ["Espera para F", "Pausa adicional si la ventana de una orden F aún no está tras el número de intentos "
                          "indicado (y tras el doble); suena un aviso acústico.", "0.5"],
        ["Intentos para F", "Número de intentos de búsqueda (de unos 20 ms) hasta la primera pausa adicional. Se "
                            "cancela al llegar al triple.", "50"],
        ["Avisar de errores", "Si W, F o f no encuentran la ventana, el script siempre se detiene (también en "
                              "bucle). Con la casilla marcada se muestra además un mensaje; si no, el motivo aparece "
                              "solo en el estado y en el registro.", "no"],
    ],
    "parameter_1": "Los números se pueden escribir con punto o coma (0.3 o 0,3). Los valores se aplican a partir "
                   "de la siguiente ejecución.",

    # 11
    "kopf_tasten": ["Tecla", "Función"],
    "tab_kuerzel": [
        ["Pausa  o  Ctrl+Alt+X", "<b>Parada de emergencia</b>: detiene al instante, aunque haya otro programa en "
                                 "primer plano."],
        ["Alt+S / botón STOP", "Detener (con HS-Winfiller+ activo)."],
        ["Alt+Z", "Ejecutar una fila"],
        ["Alt+L", "Ejecutar en bucle"],
        ["Alt+M", "Guardar la posición del ratón"],
        ["Alt+B", "Salir"],
        ["Ctrl+O / Ctrl+S", "Abrir / guardar script"],
    ],
    "abbruch_1": "Tras una parada, la fila actual avanza una fila, como hasta ahora. En un punto de parada (H) no "
                 "avanza. El <b>registro</b> muestra cada orden con su hora y mensajes como «Ventana no "
                 "encontrada»; con «Guardar» se almacena como archivo de texto.",

    # 12
    "bsp1_titel": "Trasladar registros a un formulario",
    "code_bsp1": [
        "'INCLUDE C:\\Datos\\articulos.txt",
        "fGestión de artículos",
        "K{ESC}",
        "K^n",
        "fArtículo nuevo",
        "P0.3",
        "S0",
        "K{TAB}{TAB}",
        "S1",
        "K{TAB}",
        "A02---",
        "K^s",
    ],
    "bsp1_text": "Espera la ventana de la gestión de artículos, crea un registro nuevo con Ctrl+N, espera el "
                 "formulario «Artículo nuevo …», introduce las columnas 0, 1 y 2 (la columna 2 se sustituye por "
                 "«---» si está vacía) y guarda con Ctrl+S.",
    "bsp2_titel": "Omitir filas y bifurcar",
    "code_bsp2": [
        "x05=kg           procesar solo las filas con la unidad 'kg'",
        "S0",
        "K{TAB}",
        "Y03>10           la línea siguiente solo si la columna 3 > 10",
        "K{F8}",
        "GFin",
        "KNunca se ejecuta",
        ":Fin",
        "K{ENTER}",
    ],
    "bsp2_text": "(Las notas de la derecha no forman parte del script.)",
    "bsp3_titel": "Secuencia de teclas sin tabla de datos",
    "code_bsp3": ["P5", "k2,1{ENTER}", "k{DOWN}", "k{DOWN}", "k2{ENTER}"],
    "bsp3_text": "Sin tabla cargada, el script se ejecuta una vez. Con «Espera al iniciar» en lugar de "
                 "<font name='Mono'>P5</font> se puede fijar la primera pausa sin modificar el script.",

    # 13
    "kopf_problem": ["Problema", "Causa / solución"],
    "tab_probleme": [
        ["Las teclas no llegan al programa de destino.",
         "El programa de destino no estaba en primer plano: ponga una orden de ventana (f/F/W) al principio, o use "
         "«Espera al iniciar» y haga clic a tiempo en el programa de destino."],
        ["Mensaje «No se pudieron enviar las teclas».",
         "El programa de destino se ejecuta como administrador. Inicie también HS-Winfiller+ con «Ejecutar como "
         "administrador»."],
        ["Las entradas acaban en campos equivocados o se pierden.",
         "El programa de destino es demasiado lento: use k en lugar de K y aumente la «Espera tras k», o añada "
         "pausas P, sobre todo después de Intro y al cambiar de formulario."],
        ["«Ventana no encontrada».",
         "Compruebe el título: F exige el título exacto, f solo una parte. Aumente «Intentos para F» si la ventana "
         "se abre despacio."],
        ["«No se encuentra la etiqueta …».", "Cada G necesita una línea :Nombre escrita exactamente igual."],
        ["«Se ha procesado la última fila de la tabla».",
         "La fila actual está más allá del final de la tabla: fíjela de nuevo con «Ir a la fila» o haciendo clic en "
         "la tabla."],
        ["El clic del ratón falla el blanco.",
         "Vuelva a obtener la posición con Alt+M; la posición de la ventana y la resolución deben ser las mismas "
         "que al guardarla."],
    ],

    # 14
    "alt_1": "Los scripts existentes siguen funcionando. Se han corregido estos errores del programa antiguo:",
    "alt_fehler": [
        "<font name='Mono'>J</font> repite ahora <b>exactamente n veces</b> (antes n+1), y las teclas empiezan "
        "correctamente después del número de columna de dos cifras.",
        "<font name='Mono'>Q</font> guarda el texto correctamente después del número de variable de dos cifras.",
        "<font name='Mono'>S</font> envía <b>todos</b> los «+» de una celda como carácter (antes solo el primero).",
        "En las condiciones, <font name='Mono'>&lt;&gt;</font> se reconoce como «distinto», tal como indica la "
        "documentación.",
        "<font name='Mono'>f</font> activa de forma fiable la ventana encontrada.",
        "La «Espera para F» se usa realmente.",
        "Al guardar la tabla de datos ya no se añade una columna vacía.",
    ],
    "alt_2": "Se ha eliminado el parámetro de inicio <font name='Mono'>-min</font>. Entre las novedades están: "
             "grabación del teclado, parada de emergencia por teclado, registro, resaltado de la línea actual, "
             "importación de Excel <font name='Mono'>.xlsx</font>, «Espera al iniciar», apariencia clara/oscura, "
             "interfaz en cuatro idiomas, más teclas de función en los códigos de teclas y compatibilidad con altas "
             "resoluciones de pantalla.",
}
