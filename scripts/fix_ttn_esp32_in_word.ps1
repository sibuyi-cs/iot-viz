$word = [System.Runtime.InteropServices.Marshal]::GetActiveObject('Word.Application')
$doc = $word.ActiveDocument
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
  $find.MatchWholeWord = $false
  # wdReplaceAll = 2
  return $find.Execute($findText, $false, $true, $false, $false, $false, $true, 1, $false, $repl, 2)
}

$pairs = @(
  @('This programme recommends RadioLib for Heltec V3 / SX1262. Older SX127x boards may use different stacks; match library to radio chip.',
    'This programme uses the TTN_esp32 library on the LoRa32 OLED ESP32 board. Match the pin map to your SX127x revision.'),
  @('RadioLib (LoRaWAN support).',
    'TTN_esp32 (LoRaWAN OTAA and uplinks).'),
  @('Pin RadioLib version if a known regression affects your board (document the working version for the cohort).',
    'Pin the TTN_esp32 version if a known regression affects your board (document the working version for the cohort).'),
  @('For LoRaWAN 1.0.x with RadioLib, beginOTAA(joinEUI, devEUI, NULL, appKey) is the usual pattern ( NULL nwkKey). For 1.1, supply NwkKey as required.',
    'With TTN_esp32, call ttn.join(devEui, appEui, appKey). The appEui argument is the JoinEUI. Do not publish the AppKey.'),
  @('radio.begin(...) with correct TCXO / RF switch settings for the board.',
    'ttn.begin() with this board pin map (NSS, RST, DIO0).'),
  @('node.beginOTAA(...) .',
    'ttn.join(devEui, appEui, appKey).'),
  @('node.activateOTAA() / join API for your library version.',
    'Wait until ttn.isJoined() is true, then ttn.sendBytes(payload, length, fPort).'),
  @('Print status codes to Serial; show joining / joined / join fail on OLED. Heltec V3 reminder: set TCXO 1.8 V or the radio may initialise while remaining mute.',
    'Print the join state to Serial and show joining, joined, or join fail on the OLED. Fit the antenna and use the same frequency plan as the gateway before the first join.'),
  @('Initialise the LoRa radio (pins, TCXO if required).',
    'Initialise the LoRa radio with the TTN_esp32 pin map.'),
  @('Arduino/ RadioLib setups',
    'Arduino/ TTN_esp32 setups'),
  @('Library Manager showing RadioLib installed',
    'Library Manager showing TTN_esp32 installed'),
  @('TTN-esp32',
    'TTN_esp32'),
  @('RadioLib',
    'TTN_esp32')
)

$storyHits = 0
foreach ($pair in $pairs) {
  $range = $doc.Content
  if (Replace-InRange $range $pair[0] $pair[1]) { $storyHits++ }
}

$shapeHits = 0
foreach ($s in @($doc.Shapes)) {
  try {
    if (-not $s.TextFrame.HasText) { continue }
    $t = $s.TextFrame.TextRange.Text
    $n = $t
    foreach ($pair in $pairs) { $n = $n.Replace($pair[0], $pair[1]) }
    if ($n -ne $t) {
      $s.TextFrame.TextRange.Text = $n
      $shapeHits++
    }
  } catch {}
}

$dir = 'C:\Users\student\Desktop\IoT-viz\assets\docx-figures'
$map = @{
  '7.1' = Join-Path $dir 'figure-7-1.png'
  '7.2' = Join-Path $dir 'figure-7-2.png'
  '7.3' = Join-Path $dir 'figure-7-3.png'
  '7.4' = Join-Path $dir 'figure-7-4.png'
}
$pics = 0
foreach ($s in @($doc.Shapes)) {
  try {
    if (-not $s.TextFrame.HasText) { continue }
    $t = $s.TextFrame.TextRange.Text
    foreach ($id in $map.Keys) {
      if ($t -notmatch ("Figure " + [regex]::Escape($id) + "( |—|-)")) { continue }
      $p = $s.Anchor.Paragraphs.Item(1)
      for ($i = 0; $i -lt 8 -and $p; $i++) {
        if ($p.Range.InlineShapes.Count -gt 0) {
          $inline = $p.Range.InlineShapes.Item(1)
          $rng = $inline.Range.Duplicate
          $inline.Delete()
          $pic = $doc.InlineShapes.AddPicture($map[$id], $false, $true, $rng)
          $pic.LockAspectRatio = $true
          $pic.Width = 450
          $pics++
          break
        }
        $p = $p.Next()
      }
    }
  } catch {}
}

$word.ScreenUpdating = $true
$doc.Save()
Write-Output "STORY_REPLACEMENTS=$storyHits SHAPE_BOXES=$shapeHits PICTURES=$pics SAVED=$($doc.Saved)"

# leftover RadioLib
$left = 0
foreach ($s in @($doc.Shapes)) {
  try {
    if ($s.TextFrame.HasText -and $s.TextFrame.TextRange.Text -match 'RadioLib') { $left++ }
  } catch {}
}
$find = $doc.Content.Find
$find.ClearFormatting()
$find.Text = 'RadioLib'
$find.Forward = $true
$find.Wrap = 0
$bodyLeft = 0
while ($find.Execute()) { $bodyLeft++; if ($bodyLeft -gt 10) { break } }
Write-Output "RADIO_LEFT_SHAPES=$left RADIO_LEFT_BODY=$bodyLeft"
