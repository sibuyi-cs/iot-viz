$word = [System.Runtime.InteropServices.Marshal]::GetActiveObject('Word.Application')
$doc = $null
foreach ($d in @($word.Documents)) {
  if ($d.FullName -like '*\IoT.docx') { $doc = $d; break }
}
if (-not $doc) { throw 'IoT.docx is not open in Word' }
$word.ScreenUpdating = $false
$word.DisplayAlerts = 0

function Replace-InRange($range, $findText, $repl) {
  $find = $range.Find
  $find.ClearFormatting()
  $find.Replacement.ClearFormatting()
  $find.Text = $findText
  $find.Replacement.Text = $repl
  $find.Forward = $true
  $find.Wrap = 1
  $find.Format = $false
  $find.MatchCase = $true
  return $find.Execute($findText, $false, $true, $false, $false, $false, $true, 1, $false, $repl, 2)
}

$pairs = @(
  @('TTN_esp32, U8g2, sensor libraries (DHT, BME280, etc.).',
    'TTN_esp32, Adafruit SSD1306, Adafruit GFX, and sensor libraries (DHT, BME280, etc.). Wire.h is part of the ESP32 core.'),
  @('U8g2 (OLED).',
    'Adafruit SSD1306 and Adafruit GFX (OLED).')
)

foreach ($pair in $pairs) {
  Replace-InRange $doc.Content $pair[0] $pair[1] | Out-Null
}
$shapeHits = 0
foreach ($s in @($doc.Shapes)) {
  try {
    if (-not $s.TextFrame.HasText) { continue }
    $t = $s.TextFrame.TextRange.Text
    $n = $t
    foreach ($pair in $pairs) { $n = $n.Replace($pair[0], $pair[1]) }
    if ($n -ne $t) { $s.TextFrame.TextRange.Text = $n; $shapeHits++ }
  } catch {}
}

$path = 'C:\Users\student\Desktop\IoT-viz\assets\docx-figures\figure-7-2.png'
$pics = 0
foreach ($s in @($doc.Shapes)) {
  try {
    if (-not $s.TextFrame.HasText) { continue }
    $t = $s.TextFrame.TextRange.Text
    if ($t -notmatch 'Figure 7\.2( |—|-)') { continue }
    $p = $s.Anchor.Paragraphs.Item(1)
    for ($i = 0; $i -lt 8 -and $p; $i++) {
      if ($p.Range.InlineShapes.Count -gt 0) {
        $inline = $p.Range.InlineShapes.Item(1)
        $rng = $inline.Range.Duplicate
        $inline.Delete()
        $pic = $doc.InlineShapes.AddPicture($path, $false, $true, $rng)
        $pic.LockAspectRatio = $true
        $pic.Width = 450
        $pics++
        break
      }
      $p = $p.Next()
    }
  } catch {}
}

$doc.Save()
$word.ScreenUpdating = $true
$left = 0
$find = $doc.Content.Find
$find.ClearFormatting()
$find.Text = 'U8g2'
$find.Forward = $true
$find.Wrap = 0
while ($find.Execute()) { $left++; if ($left -gt 5) { break } }
Write-Output "SHAPES=$shapeHits PICS=$pics U8G2_LEFT=$left SAVED=$($doc.Saved)"
