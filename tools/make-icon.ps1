# Optional -LogoPath: dasselbe Motiv als Projekt-Logo (PNG, Standard 512 px, z. B. für SourceForge)
param([string]$IcoPath, [string]$PreviewPath, [string]$LogoPath, [int]$LogoSize = 512)
Add-Type -AssemblyName System.Drawing
$ErrorActionPreference = 'Stop'

function C($hex, $a = 255) { $c = [System.Drawing.ColorTranslator]::FromHtml($hex); [System.Drawing.Color]::FromArgb($a, $c) }

function RoundRect([float]$x, [float]$y, [float]$w, [float]$h, [float]$r) {
    $p = New-Object System.Drawing.Drawing2D.GraphicsPath
    $d = 2 * $r
    $p.AddArc($x, $y, $d, $d, 180, 90)
    $p.AddArc($x + $w - $d, $y, $d, $d, 270, 90)
    $p.AddArc($x + $w - $d, $y + $h - $d, $d, $d, 0, 90)
    $p.AddArc($x, $y + $h - $d, $d, $d, 90, 90)
    $p.CloseFigure()
    $p
}

# Zeichnet das Motiv auf einer 256er-Fläche; $detail = false für kleine Größen (16-32 px)
function Draw([System.Drawing.Graphics]$g, [bool]$detail) {
    $g.SmoothingMode = 'AntiAlias'
    $g.PixelOffsetMode = 'HighQuality'

    # Hintergrund: abgerundetes Quadrat, Verlauf Dunkelblau -> Cyan
    $bg = RoundRect 8 8 240 240 52
    $bgBrush = New-Object System.Drawing.Drawing2D.LinearGradientBrush ([System.Drawing.PointF]::new(0, 0)), ([System.Drawing.PointF]::new(256, 256)), (C '#1E3A8A'), (C '#0891B2')
    $g.FillPath($bgBrush, $bg)
    if ($detail) {
        # feines Schaltkreis-Raster im Hintergrund
        $grid = New-Object System.Drawing.Pen (C '#FFFFFF' 18), 2
        foreach ($i in 0..5) { $g.DrawLine($grid, 30, 40 + $i * 14, 110 - $i * 8, 40 + $i * 14) }
        $dot = New-Object System.Drawing.SolidBrush (C '#FFFFFF' 40)
        foreach ($i in 0..5) { $g.FillEllipse($dot, 106 - $i * 8, 36 + $i * 14, 8, 8) }
    }

    # Tastatur
    $kx = 24; $ky = 118; $kw = 208; $kh = 104
    $shadow = RoundRect ($kx + 3) ($ky + 7) $kw $kh 18
    $g.FillPath((New-Object System.Drawing.SolidBrush (C '#0F172A' 70)), $shadow)
    $kb = RoundRect $kx $ky $kw $kh 18
    $kbBrush = New-Object System.Drawing.Drawing2D.LinearGradientBrush ([System.Drawing.PointF]::new(0, $ky)), ([System.Drawing.PointF]::new(0, $ky + $kh)), (C '#F8FAFC'), (C '#CBD5E1')
    $g.FillPath($kbBrush, $kb)

    $keyBrush = New-Object System.Drawing.SolidBrush (C '#334155')
    $hot = New-Object System.Drawing.SolidBrush (C '#22D3EE')
    $gap = 5; $pad = 12
    $innerW = $kw - 2 * $pad
    if ($detail) { $rows = @(7, 6, 0) } else { $rows = @(4, 3, 0) }
    $rowH = if ($detail) { 22 } else { 26 }
    $pressed = $null
    for ($r = 0; $r -lt 3; $r++) {
        $y = $ky + $pad + $r * ($rowH + $gap)
        if ($r -eq 2) {
            # Leertaste mit seitlichen Tasten
            $side = if ($detail) { 30 } else { 40 }
            $g.FillPath($keyBrush, (RoundRect ($kx + $pad) $y $side $rowH 5))
            $g.FillPath($keyBrush, (RoundRect ($kx + $pad + $side + $gap) $y ($innerW - 2 * ($side + $gap)) $rowH 5))
            $g.FillPath($keyBrush, (RoundRect ($kx + $kw - $pad - $side) $y $side $rowH 5))
            continue
        }
        $n = $rows[$r]
        $off = if ($r -eq 1) { if ($detail) { 12 } else { 16 } } else { 0 }
        $w = ($innerW - $off - ($n - 1) * $gap) / $n
        for ($k = 0; $k -lt $n; $k++) {
            $x = $kx + $pad + $off + $k * ($w + $gap)
            $isHot = ($r -eq 0 -and $k -eq ($n - 3))
            if ($isHot) { $pressed = @{ X = $x; Y = $y; W = $w } }
            $g.FillPath($(if ($isHot) { $hot } else { $keyBrush }), (RoundRect $x ($y + $(if ($isHot) { 2 } else { 0 })) $w $rowH 5))
        }
    }

    # Leuchten um die gedrückte Taste
    $tipX = $pressed.X + $pressed.W / 2; $tipY = $pressed.Y + 4
    $glow = New-Object System.Drawing.Drawing2D.GraphicsPath
    $glow.AddEllipse($tipX - 46, $tipY - 30, 92, 60)
    $pgb = New-Object System.Drawing.Drawing2D.PathGradientBrush $glow
    $pgb.CenterColor = C '#67E8F9' 150
    $pgb.SurroundColors = @((C '#67E8F9' 0))
    $g.FillPath($pgb, $glow)

    # Klick-Wellen
    $wave = New-Object System.Drawing.Pen (C '#A5F3FC'), $(if ($detail) { 4 } else { 7 })
    $wave.StartCap = 'Round'; $wave.EndCap = 'Round'
    $g.DrawArc($wave, $tipX - 44, $tipY - 36, 34, 34, 200, 70)
    if ($detail) { $g.DrawArc($wave, $tipX - 60, $tipY - 50, 52, 52, 205, 60) }

    # Digitaler Finger: von oben rechts auf die Taste
    $state = $g.Save()
    $g.TranslateTransform($tipX, $tipY)
    $g.RotateTransform(24)
    $fw = if ($detail) { 52 } else { 64 }      # Fingerbreite
    $solid = if ($detail) { 84 } else { 80 }   # massiver Teil ab Fingerkuppe
    # Finger: runde Kuppe unten, nach oben leicht breiter werdend
    $finger = New-Object System.Drawing.Drawing2D.GraphicsPath
    $r = $fw / 2
    $finger.AddArc(-$r, -$fw, $fw, $fw, 0, 180)                       # Kuppe
    $finger.AddLine(-$r, -$r, -$r - 4, -$solid - 40)
    $finger.AddLine($r + 4, -$solid - 40, $r, -$r)
    $finger.CloseFigure()
    $fBrush = New-Object System.Drawing.Drawing2D.LinearGradientBrush ([System.Drawing.PointF]::new(-$r, 0)), ([System.Drawing.PointF]::new($r, 0)), (C '#FFFFFF'), (C '#A5F3FC')
    $outline = New-Object System.Drawing.Pen (C '#22D3EE'), $(if ($detail) { 4 } else { 7 })
    $outline.LineJoin = 'Round'

    # Finger löst sich zum Ansatz hin in Pixel auf: nur der vordere Teil wird massiv gezeichnet
    $g.SetClip((New-Object System.Drawing.RectangleF (-100), (-$solid), 200, ($solid + 20)), 'Replace')
    $g.FillPath($fBrush, $finger)
    $g.DrawPath($outline, $finger)
    $g.ResetClip()

    # Fingernagel (Oberseite nahe der Kuppe)
    $nail = RoundRect (-$r + 10) (-$fw + 2) ($fw - 20) ($r + 2) ($r / 2 - 2)
    $g.FillPath((New-Object System.Drawing.SolidBrush (C '#ECFEFF')), $nail)
    $g.DrawPath((New-Object System.Drawing.Pen (C '#67E8F9'), $(if ($detail) { 2.5 } else { 5 })), $nail)

    # Gelenkfalten
    $crease = New-Object System.Drawing.Pen (C '#67E8F9'), $(if ($detail) { 3 } else { 6 })
    $crease.StartCap = 'Round'; $crease.EndCap = 'Round'
    $g.DrawArc($crease, -$r + 12, -$solid + 16, $fw - 24, 10, 200, 140)
    if ($detail) {
        $g.DrawArc($crease, -$r + 16, -$solid + 28, $fw - 32, 8, 200, 140)
        # Leiterbahn mit Kontaktpunkt (digital)
        $trace = New-Object System.Drawing.Pen (C '#0891B2'), 3
        $trace.StartCap = 'Round'; $trace.EndCap = 'Round'
        $g.DrawLines($trace, [System.Drawing.PointF[]]@([System.Drawing.PointF]::new(-14, -$solid + 2), [System.Drawing.PointF]::new(-14, -$fw - 8), [System.Drawing.PointF]::new(-6, -$fw - 2)))
        $g.FillEllipse((New-Object System.Drawing.SolidBrush (C '#0891B2')), -8, -$fw - 5, 8, 8)
    }

    # Pixel am Fingeransatz (digital), nach oben lichter
    $px = New-Object System.Drawing.SolidBrush (C '#ECFEFF')
    $px2 = New-Object System.Drawing.SolidBrush (C '#67E8F9')
    $s = if ($detail) { 10 } else { 15 }
    $y0 = -$solid - $s - 3
    $cells = if ($detail) {
        @(@(-26, 0, 1), @(-13, 0, 2), @(0, 0, 1), @(13, 0, 2), @(-20, -13, 2), @(-7, -13, 1), @(9, -13, 1), @(-13, -26, 1), @(3, -26, 2), @(-4, -39, 1))
    } else {
        @(@(-30, 0, 1), @(-12, 0, 2), @(6, 0, 1), @(-21, -18, 2), @(-3, -18, 1))
    }
    foreach ($c in $cells) { $g.FillRectangle($(if ($c[2] -eq 1) { $px } else { $px2 }), $c[0], $y0 + $c[1], $s, $s) }
    $g.Restore($state)
}

function Render([int]$size) {
    $detail = $size -ge 48
    $big = New-Object System.Drawing.Bitmap 256, 256
    $g = [System.Drawing.Graphics]::FromImage($big)
    $g.Clear([System.Drawing.Color]::Transparent)
    Draw $g $detail
    $g.Dispose()
    if ($size -eq 256) { return $big }
    $bmp = New-Object System.Drawing.Bitmap $size, $size
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.InterpolationMode = 'HighQualityBicubic'
    $g.PixelOffsetMode = 'HighQuality'
    $g.DrawImage($big, 0, 0, $size, $size)
    $g.Dispose(); $big.Dispose()
    $bmp
}

$sizes = 16, 24, 32, 48, 64, 128, 256
$pngs = foreach ($s in $sizes) {
    $b = Render $s
    $ms = New-Object System.IO.MemoryStream
    $b.Save($ms, [System.Drawing.Imaging.ImageFormat]::Png)
    $b.Dispose()
    , $ms.ToArray()
}

# ICO mit PNG-Einträgen schreiben
$out = New-Object System.IO.MemoryStream
$w = New-Object System.IO.BinaryWriter $out
$w.Write([uint16]0); $w.Write([uint16]1); $w.Write([uint16]$sizes.Count)
$offset = 6 + 16 * $sizes.Count
for ($i = 0; $i -lt $sizes.Count; $i++) {
    $dim = if ($sizes[$i] -ge 256) { 0 } else { $sizes[$i] }
    $w.Write([byte]$dim); $w.Write([byte]$dim); $w.Write([byte]0); $w.Write([byte]0)
    $w.Write([uint16]1); $w.Write([uint16]32); $w.Write([uint32]$pngs[$i].Length); $w.Write([uint32]$offset)
    $offset += $pngs[$i].Length
}
foreach ($p in $pngs) { $w.Write($p) }
$w.Flush()
[System.IO.File]::WriteAllBytes($IcoPath, $out.ToArray())

# Vorschau: alle Größen nebeneinander auf hellem und dunklem Grund
$prev = New-Object System.Drawing.Bitmap 760, 560
$g = [System.Drawing.Graphics]::FromImage($prev)
$g.Clear((C '#F3F4F6'))
$g.FillRectangle((New-Object System.Drawing.SolidBrush (C '#1F2937')), 0, 280, 760, 280)
$big = Render 256
$g.DrawImage($big, 12, 12, 256, 256)
$g.DrawImage($big, 12, 292, 256, 256)
$x = 290
foreach ($s in 128, 64, 48, 32, 24, 16) {
    $b = Render $s
    $g.DrawImage($b, $x, 140 - $s / 2, $s, $s)
    $g.DrawImage($b, $x, 420 - $s / 2, $s, $s)
    $x += $s + 24
}
$prev.Save($PreviewPath, [System.Drawing.Imaging.ImageFormat]::Png)
"ok $((Get-Item $IcoPath).Length) bytes"

if ($LogoPath) {
    # Motiv direkt in der Zielgröße zeichnen (nicht hochskalieren)
    $logo = New-Object System.Drawing.Bitmap $LogoSize, $LogoSize
    $g = [System.Drawing.Graphics]::FromImage($logo)
    $g.Clear([System.Drawing.Color]::Transparent)
    $g.ScaleTransform($LogoSize / 256, $LogoSize / 256)
    Draw $g $true
    $g.Dispose()
    $logo.Save([System.IO.Path]::GetFullPath($LogoPath), [System.Drawing.Imaging.ImageFormat]::Png)
    $logo.Dispose()
    "Logo: $([System.IO.Path]::GetFullPath($LogoPath))"
}
