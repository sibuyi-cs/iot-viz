$word = [Runtime.InteropServices.Marshal]::GetActiveObject("Word.Application")
$word.ScreenUpdating = $false
$doc = $word.Documents | Where-Object { $_.FullName -like "*Short Learning Programme.docx" }
if (-not $doc) { throw "document not open" }

$anchor = $null
foreach ($p in $doc.Paragraphs) {
  $probe = $p.Range.Duplicate
  $probe.MoveEnd(1, -1) | Out-Null
  if ($probe.Text -eq "Module 11 checkpoint") {
    $anchor = $p.Range
    break
  }
}
if (-not $anchor) { throw "Module 11 checkpoint not found" }

function Get-CodeBlock([string]$path) {
  $text = [System.IO.File]::ReadAllText($path)
  $text = $text.TrimEnd("`r", "`n")
  return ($text -replace "`r`n", "`n" -replace "`n", [string]([char]11))
}

$html = Get-CodeBlock "C:\Users\student\Desktop\IoT-viz\dashboard\desk.html"
$css = Get-CodeBlock "C:\Users\student\Desktop\IoT-viz\dashboard\desk.css"
$js = Get-CodeBlock "C:\Users\student\Desktop\IoT-viz\dashboard\desk.js"
$break = [string]([char]13)
$block = @(
  "Dashboard front-end source. These three files are separate from Node-RED.",
  "desk.html",
  $html,
  "desk.css",
  $css,
  "desk.js",
  $js
) -join $break
$block += $break

$anchor.Collapse(1) | Out-Null
$start = $anchor.Start
$anchor.InsertBefore($block)

$inserted = $doc.Range($start, $anchor.Start)
$inserted.Font.Name = "Calibri"
$inserted.Font.Size = 11

$names = @("desk.html", "desk.css", "desk.js")
foreach ($p in $doc.Paragraphs) {
  if ($p.Range.Start -lt $start) { continue }
  if ($p.Range.Start -ge $anchor.Start) { break }
  $probe = $p.Range.Duplicate
  $probe.MoveEnd(1, -1) | Out-Null
  $text = $probe.Text
  if ($names -contains $text) {
    $probe.Font.Name = "Calibri"
    $probe.Font.Size = 14
    $probe.Font.Bold = $true
  } elseif ($text.StartsWith("Dashboard front-end source")) {
    $probe.Font.Name = "Calibri"
    $probe.Font.Size = 12
    $probe.Font.Bold = $true
  } else {
    $probe.Font.Name = "Consolas"
    $probe.Font.Size = 9
    $probe.Font.Bold = $false
  }
}

$doc.Save()
$word.ScreenUpdating = $true
Write-Output "INSERTED start=$start end=$($anchor.Start) SAVED=$($doc.Saved)"
