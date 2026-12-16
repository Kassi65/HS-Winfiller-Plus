# Erzeugt den Screenshot des Hauptfensters für die Anleitung (docs/img/hauptfenster_<Sprache>.png).
# Startet die EXE mit dem Beispiel-Script, nimmt das Fenster vom Bildschirm auf und beendet sie wieder.
# Aufruf aus dem Repo-Stamm (nach dotnet publish):  pwsh tools/make-screenshot.ps1 -Sprache de|en|es|fr
# Hinweis: Bei geänderter Oberfläche die Markierungen (Nummern) in tools/make-manual.py anpassen.

param(
    [string]$Exe = (Join-Path $PSScriptRoot '..\publish\HS-Winfiller+.exe'),
    [ValidateSet('de', 'en', 'es', 'fr')][string]$Sprache = 'de',
    [string]$Script = (Join-Path $PSScriptRoot (@{ de = 'Beispiel'; en = 'Example'; es = 'Ejemplo'; fr = 'Exemple' }[$Sprache] + '.fil')),
    [string]$Out = (Join-Path $PSScriptRoot "..\docs\img\hauptfenster_$Sprache.png")
)

$Exe = (Resolve-Path $Exe).Path
$Script = (Resolve-Path $Script).Path
$Out = [System.IO.Path]::GetFullPath($Out)

Add-Type -AssemblyName System.Drawing
Add-Type @"
using System;
using System.Runtime.InteropServices;
public static class ShotWin32 {
    [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L, T, R, B; }
    [DllImport("dwmapi.dll")] public static extern int DwmGetWindowAttribute(IntPtr h, int a, out RECT r, int s);
    [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
    [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr hdc, uint flags);
}
"@

$p = Start-Process -FilePath $Exe -ArgumentList "/lang:$Sprache", "`"$Script`"" -PassThru
try {
    for ($i = 0; $i -lt 60 -and $p.MainWindowHandle -eq 0; $i++) { Start-Sleep -Milliseconds 500; $p.Refresh() }
    if ($p.MainWindowHandle -eq 0) { throw "Fenster nicht gefunden" }
    Start-Sleep -Seconds 4
    $hwnd = $p.MainWindowHandle
    # PrintWindow nimmt nur dieses Fenster auf – auch wenn andere Fenster davor liegen
    # (nie den Bildschirm abfotografieren, sonst landen fremde Inhalte im Bild)
    $win = New-Object ShotWin32+RECT
    [ShotWin32]::GetWindowRect($hwnd, [ref]$win) | Out-Null
    $frame = New-Object ShotWin32+RECT
    [ShotWin32]::DwmGetWindowAttribute($hwnd, 9, [ref]$frame, 16) | Out-Null   # DWMWA_EXTENDED_FRAME_BOUNDS (ohne Schatten)
    $full = New-Object System.Drawing.Bitmap ($win.R - $win.L), ($win.B - $win.T)
    $g = [System.Drawing.Graphics]::FromImage($full)
    $hdc = $g.GetHdc()
    $ok = [ShotWin32]::PrintWindow($hwnd, $hdc, 2)   # PW_RENDERFULLCONTENT
    $g.ReleaseHdc($hdc); $g.Dispose()
    if (-not $ok) { $full.Dispose(); throw "PrintWindow fehlgeschlagen" }
    $w = $frame.R - $frame.L; $h = $frame.B - $frame.T
    $crop = New-Object System.Drawing.Rectangle ($frame.L - $win.L), ($frame.T - $win.T), $w, $h
    $bmp = $full.Clone($crop, $full.PixelFormat)
    $bmp.Save($Out, [System.Drawing.Imaging.ImageFormat]::Png)
    $bmp.Dispose(); $full.Dispose()
    "Screenshot ${w}x${h} -> $Out"
}
finally {
    # hart beenden, damit die Registry-Einstellungen (zuletzt benutzte Dateien) nicht überschrieben werden
    Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue
}
