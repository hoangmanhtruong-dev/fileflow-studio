# Vẽ bộ logo FileFlow Studio bằng vector (WPF) và xuất mọi cỡ cần cho gói MSIX, biểu tượng ứng dụng, trang Store và add-on Pro.
# Chạy:  pwsh -File packaging\make-logo.ps1            (ghi đè vào repo)
#        pwsh -File packaging\make-logo.ps1 -OutDir x  (chỉ xuất thử vào thư mục khác, giữ nguyên cấu trúc)
param([string]$OutDir)

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName PresentationCore, WindowsBase
$repo = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$root = if ($OutDir) { $OutDir } else { $repo }
$culture = [Globalization.CultureInfo]::InvariantCulture

function Color([string]$hex) { [Windows.Media.ColorConverter]::ConvertFromString($hex) }
function Solid([string]$hex) { $b = [Windows.Media.SolidColorBrush]::new((Color $hex)); $b.Freeze(); $b }
function Gradient([string]$from, [string]$to, [double]$angle = 90) {
    $b = [Windows.Media.LinearGradientBrush]::new((Color $from), (Color $to), $angle); $b.Freeze(); $b
}
function Geo([string]$data) { [Windows.Media.Geometry]::Parse($data) }
function Pen($brush, [double]$width) {
    $p = [Windows.Media.Pen]::new($brush, $width); $p.StartLineCap = 'Round'; $p.EndLineCap = 'Round'; $p.LineJoin = 'Round'; $p
}

# Biểu tượng trên khung 1024 x 1024. Cỡ nhỏ bỏ tờ giấy phía sau và vẽ nét đậm hơn để còn đọc được.
function Draw-Mark($dc, [bool]$small) {
    $dc.DrawRoundedRectangle((Gradient '#38A9FF' '#0956C9'), $null, [Windows.Rect]::new(32, 32, 960, 960), 220, 220)
    # ánh sáng nhẹ ở nửa trên
    $dc.DrawRoundedRectangle((Gradient '#33FFFFFF' '#00FFFFFF'), $null, [Windows.Rect]::new(32, 32, 960, 520), 220, 220)

    if (-not $small) {
        $dc.PushTransform([Windows.Media.RotateTransform]::new(-11, 470, 520))
        $dc.DrawRoundedRectangle((Solid '#59FFFFFF'), $null, [Windows.Rect]::new(268, 230, 380, 520), 58, 58)
        $dc.Pop()
    }

    # tờ tài liệu có góc gấp
    $dc.DrawGeometry((Solid '#30052A66'), $null, (Geo 'M372,238 L638,238 L778,378 L778,758 Q778,818 718,818 L372,818 Q312,818 312,758 L312,298 Q312,238 372,238 Z'))
    $dc.DrawGeometry((Gradient '#FFFFFF' '#EAF3FF'), $null, (Geo 'M372,214 L638,214 L778,354 L778,734 Q778,794 718,794 L372,794 Q312,794 312,734 L312,274 Q312,214 372,214 Z'))
    $dc.DrawGeometry((Solid '#B9D6FF'), $null, (Geo 'M638,214 L638,306 Q638,354 686,354 L778,354 Z'))

    # dòng chảy xuyên qua tài liệu, viền trắng để tách khỏi nền
    $width = if ($small) { 104 } else { 76 }
    $path = Geo 'M170,632 C330,632 372,452 512,452 C646,452 662,592 826,592'
    $head = Geo 'M760,498 L866,592 L760,686'
    $halo = Pen (Solid '#FFFFFF') ($width + 40)
    $dc.DrawGeometry($null, $halo, $path); $dc.DrawGeometry($null, $halo, $head)
    $flow = [Windows.Media.LinearGradientBrush]::new((Color '#19D3C5'), (Color '#007AFF'), [Windows.Point]::new(170, 540), [Windows.Point]::new(866, 540))
    $flow.MappingMode = 'Absolute'
    $ink = Pen $flow $width
    $dc.DrawGeometry($null, $ink, $path); $dc.DrawGeometry($null, $ink, $head)
}

function Text([string]$value, [double]$size, $brush, [string]$weight = 'SemiBold') {
    $face = [Windows.Media.Typeface]::new([Windows.Media.FontFamily]::new('Segoe UI'), [Windows.FontStyles]::Normal,
        [Windows.FontWeights]::$weight, [Windows.FontStretches]::Normal)
    [Windows.Media.FormattedText]::new($value, $culture, [Windows.FlowDirection]::LeftToRight, $face, $size, $brush, 1.0)
}
function Draw-TextCentered($dc, $text, [double]$cx, [double]$y) { $dc.DrawText($text, [Windows.Point]::new($cx - $text.Width / 2, $y)) }

# Vẽ biểu tượng vào một ô vuông cạnh $side có góc trên trái ($x,$y).
function Place-Mark($dc, [double]$x, [double]$y, [double]$side, [bool]$small = $false) {
    $dc.PushTransform([Windows.Media.TranslateTransform]::new($x, $y))
    $dc.PushTransform([Windows.Media.ScaleTransform]::new($side / 1024, $side / 1024))
    Draw-Mark $dc $small
    $dc.Pop(); $dc.Pop()
}

function Render([int]$w, [int]$h, [scriptblock]$draw) {
    $visual = [Windows.Media.DrawingVisual]::new()
    $dc = $visual.RenderOpen()
    & $draw $dc
    $dc.Close()
    $bitmap = [Windows.Media.Imaging.RenderTargetBitmap]::new($w, $h, 96, 96, [Windows.Media.PixelFormats]::Pbgra32)
    $bitmap.Render($visual)
    $encoder = [Windows.Media.Imaging.PngBitmapEncoder]::new()
    $encoder.Frames.Add([Windows.Media.Imaging.BitmapFrame]::Create($bitmap))
    $stream = [IO.MemoryStream]::new()
    $encoder.Save($stream)
    , $stream.ToArray()
}

function Save([string]$relative, [byte[]]$bytes) {
    $path = Join-Path $root $relative
    New-Item -ItemType Directory -Force (Split-Path $path) | Out-Null
    [IO.File]::WriteAllBytes($path, $bytes)
    "  $relative"
}

# Ô vuông: biểu tượng chiếm $fill phần cạnh, nền trong suốt.
function Square([int]$size, [double]$fill = 1.0) {
    Render $size $size { param($dc) $side = $size * $fill; Place-Mark $dc (($size - $side) / 2) (($size - $side) / 2) $side ($size -le 48) }
}

"Gói MSIX:"
Save 'packaging\msix\Assets\StoreLogo.png' (Square 50)
Save 'packaging\msix\Assets\Square44x44Logo.png' (Square 44)
Save 'packaging\msix\Assets\Square150x150Logo.png' (Square 150 0.72)
Save 'packaging\msix\Assets\AppIcon_512x512.png' (Square 512)
Save 'packaging\msix\Assets\Wide310x150Logo.png' (Render 310 150 { param($dc) Place-Mark $dc 107 27 96 })
Save 'packaging\msix\Assets\SplashScreen.png' (Render 620 300 { param($dc) Place-Mark $dc 230 70 160 })

"Trang Store:"
foreach ($size in 71, 150, 300) { Save "packaging\msix\StoreListingAssets\AppTile_${size}x${size}.png" (Square $size) }
Save 'packaging\msix\StoreListingAssets\BoxArt_1080x1080.png' (Render 1080 1080 {
        param($dc)
        $dc.DrawRectangle((Gradient '#14284A' '#071225'), $null, [Windows.Rect]::new(0, 0, 1080, 1080))
        Place-Mark $dc 280 170 520
        Draw-TextCentered $dc (Text 'FileFlow Studio' 96 (Solid '#FFFFFF') 'Bold') 540 760
        Draw-TextCentered $dc (Text 'PDF · Documents · Images · Batch Rename' 38 (Solid '#A9C4EC') 'Normal') 540 900
    })
Save 'packaging\msix\StoreListingAssets\PosterArt_720x1080.png' (Render 720 1080 {
        param($dc)
        $dc.DrawRectangle((Gradient '#14284A' '#071225'), $null, [Windows.Rect]::new(0, 0, 720, 1080))
        Place-Mark $dc 150 210 420
        Draw-TextCentered $dc (Text 'FileFlow Studio' 68 (Solid '#FFFFFF') 'Bold') 360 700
        Draw-TextCentered $dc (Text 'PDF · Documents · Images' 32 (Solid '#A9C4EC') 'Normal') 360 806
        Draw-TextCentered $dc (Text 'Batch Rename' 32 (Solid '#A9C4EC') 'Normal') 360 852
    })

"Add-on Pro (nhãn PRO):"
Save 'packaging\msix\Assets\addon_pro_300x300.png' (Render 300 300 {
        param($dc)
        Place-Mark $dc 12 0 276
        $dc.DrawRoundedRectangle((Solid '#40000000'), $null, [Windows.Rect]::new(62, 208, 176, 76), 38, 38)
        $dc.DrawRoundedRectangle((Gradient '#FFE08A' '#F5A623'), (Pen (Solid '#FFFFFF') 5), [Windows.Rect]::new(62, 202, 176, 76), 38, 38)
        Draw-TextCentered $dc (Text 'PRO' 46 (Solid '#3A2400') 'Black') 150 208
    })

"Biểu tượng ứng dụng (.ico):"
$sizes = 16, 20, 24, 32, 48, 64, 128, 256
$images = foreach ($s in $sizes) { , (Square $s) }
$ico = [IO.MemoryStream]::new()
$writer = [IO.BinaryWriter]::new($ico)
$writer.Write([uint16]0); $writer.Write([uint16]1); $writer.Write([uint16]$sizes.Count)
$offset = 6 + 16 * $sizes.Count
for ($i = 0; $i -lt $sizes.Count; $i++) {
    $dim = [byte]$(if ($sizes[$i] -ge 256) { 0 } else { $sizes[$i] })
    $writer.Write($dim); $writer.Write($dim); $writer.Write([byte]0); $writer.Write([byte]0)
    $writer.Write([uint16]1); $writer.Write([uint16]32)
    $writer.Write([uint32]$images[$i].Length); $writer.Write([uint32]$offset)
    $offset += $images[$i].Length
}
foreach ($image in $images) { $writer.Write([byte[]]$image) }
$writer.Flush()
Save 'src\BFR.App\Resources\app.ico' ($ico.ToArray())
