HS-Winfiller+  –  Reproductor de macros de teclado
Versión 4.2.0                                 © HubeSoft 2000-2026
====================================================================
English: README.txt   Deutsch: README.de.txt   Français: README.fr.txt

¿QUÉ ES?
HS-Winfiller+ introduce automáticamente datos de una tabla separada por
tabuladores (o de un archivo de Excel) en los formularios de otros
programas de Windows. Lo controla un script de órdenes (*.fil) que se
ejecuta una vez por cada fila de la tabla.
Sucesor de HS_WinFiller 1.x: los scripts .fil y los archivos de datos
existentes siguen funcionando sin cambios.

ARCHIVOS
  HS-Winfiller+.exe              el programa (portátil, un solo archivo)
  HS-Winfiller+_Guia.pdf         manual detallado con todas las órdenes
  HS-Winfiller+_Manual.pdf       el mismo manual en inglés
  HS-Winfiller+_Anleitung.pdf    ... en alemán
  HS-Winfiller+_Guide.pdf        ... en francés
  README.es.txt                  este archivo
  README.txt, README.de.txt, README.fr.txt   inglés, alemán, francés

REQUISITOS
  Windows 10 u 11, 64 bits. No requiere instalación, ni .NET, ni el
  runtime de VB. Copie el EXE en cualquier carpeta e inícielo.

GUÍA RÁPIDA
  1. "Abrir tabla" (.txt/.dat separado por tabuladores) o "Importar Excel".
  2. "Abrir script" (.fil) o escriba el script en el editor.
  3. Haga clic en la primera fila de la tabla.
  4. Pulse "Una fila" (una fila) o "En bucle" (todas las filas).
     Si el script no tiene orden de ventana (W/F/f), fije una "Espera al
     iniciar" y cambie entretanto al programa de destino.

GRABACIÓN
  "Grabar" escribe en el script, como líneas k, lo que se teclea en el
  programa de destino (después de la línea del cursor). Antes se aplica
  la "Espera al iniciar". La primera línea anota como comentario el
  título de la ventana, p. ej. #F*Sin título – Editor. Cada tecla
  especial (Tab, Intro, flechas, Inicio, Fin, Retroceso, teclas F ...) y
  cada combinación con Ctrl/Alt empieza una línea nueva, p. ej.
  kGarcía{TAB}. No se graban los clics ni las pausas.
  Fin: pulse Ctrl 3 veces seguidas o STOP.

PARADA DE EMERGENCIA
  Tecla PAUSA  o  Ctrl+Alt+X   (también con otro programa en primer
  plano), además del botón STOP o Alt+S.

ATAJOS DE TECLADO
  Alt+Z  Una fila         Alt+L  En bucle          Alt+M  Guardar posición del ratón
  Alt+B  Salir            Ctrl+O Abrir script      Ctrl+S Guardar script

IDIOMA
  Español, inglés, alemán, francés. En el primer inicio se usa el idioma
  de Windows (si es otro, inglés). Se cambia con el botón del globo
  terráqueo, arriba a la derecha. Para un solo inicio:
  HS-Winfiller+.exe /lang:es  (o en, de, fr)
  Los números y fechas importados de Excel siguen la configuración
  regional de Windows, no el idioma del programa.

AJUSTES
  Se guardan al salir en el registro, en
  HKEY_CURRENT_USER\Software\HS-Winfiller+

NOTAS
  - Si el programa de destino se ejecuta como administrador, inicie
    también HS-Winfiller+ con "Ejecutar como administrador".
  - Si el Explorador aún muestra el icono antiguo, cambie el nombre del
    EXE o muévalo (Windows guarda los iconos en caché).
  - Todas las órdenes: botón "Ayuda" del programa o el manual.
