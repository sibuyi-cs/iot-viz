$word = [System.Runtime.InteropServices.Marshal]::GetActiveObject('Word.Application')
$word.ScreenUpdating = $false
$word.DisplayAlerts = 0

function Update-Doc($doc) {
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
    @("global.set('latest', payload) for the HTML poll API.",
      'Insert each valid reading into a Supabase table named readings, using an HTTP request node. The row remains after Node-RED restarts.'),
    @('File write for simple logs.',
      'File write only as an optional local log.'),
    @('Database nodes (InfluxDB, SQLite) as extensions.',
      'InfluxDB or SQLite only if you later need a second store beside Supabase.'),
    @('HTTP request to external APIs.',
      'Other HTTP calls, such as webhooks, only after the Supabase insert succeeds.'),
    @('For the core programme, latest-value store + HTTP endpoint is enough.',
      'For the core programme, store the reading in Supabase, then serve the newest row to the dashboard. Keep the service-role key in a Node-RED credential, not in the flow or the report, and enable row level security on readings.'),
    @('global context showing latest reading',
      'Supabase table showing the latest reading'),
    @('HTTP in GET /api/latest → read global latest → HTTP response (JSON).',
      'POST the reading to Supabase. GET /api/latest reads the newest row and returns JSON.'),
    @('Debug shows a flat reading object; /api/latest returns JSON; alarms flip when thresholds are crossed.',
      'Debug shows a flat reading object; Supabase stores the row; /api/latest returns that JSON; alarms flip when thresholds are crossed.')
  )
  $hits = 0
  foreach ($pair in $pairs) {
    if (Replace-InRange $doc.Content $pair[0] $pair[1]) { $hits++ }
    foreach ($s in @($doc.Shapes)) {
      try {
        if (-not $s.TextFrame.HasText) { continue }
        $t = $s.TextFrame.TextRange.Text
        $n = $t.Replace($pair[0], $pair[1])
        if ($n -ne $t) { $s.TextFrame.TextRange.Text = $n }
      } catch {}
    }
  }
  $dir = 'C:\Users\student\Desktop\IoT-viz\assets\docx-figures'
  $map = @{
    '9.5' = Join-Path $dir 'figure-9-5.png'
    '9.6' = Join-Path $dir 'figure-9-6.png'
    '9.8' = Join-Path $dir 'figure-9-8.png'
    '9.9' = Join-Path $dir 'figure-9-9.png'
  }
  $pics = 0
  foreach ($s in @($doc.Shapes)) {
    try {
      if (-not $s.TextFrame.HasText) { continue }
      $t = $s.TextFrame.TextRange.Text
      foreach ($id in @('9.5','9.6','9.8','9.9')) {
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
  $doc.Save()
  Write-Output ($doc.Name + " REPLACEMENTS=" + $hits + " PICS=" + $pics)
}

$targets = @()
foreach ($d in @($word.Documents)) {
  if ($d.FullName -like '*\IoT.docx') { $targets += $d }
}
if ($targets.Count -eq 0) { throw 'IoT.docx is not open' }
foreach ($d in $targets) { Update-Doc $d }

$ePath = 'E:\CS SIBUYI\IoT.docx'
$already = $false
foreach ($d in @($word.Documents)) { if ($d.FullName -eq $ePath) { $already = $true } }
if (-not $already -and (Test-Path -LiteralPath $ePath)) {
  $extra = $word.Documents.Open($ePath, $false, $false, $false)
  Update-Doc $extra
  $extra.Close()
}
$word.ScreenUpdating = $true
