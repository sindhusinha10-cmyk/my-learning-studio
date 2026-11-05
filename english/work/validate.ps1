$content = Get-Content 'f:\Code by Akshat\mppsc\english\book\src\01-grammar-foundations.html' -Raw

# Check for em-dashes and en-dashes
$emDashCount = ($content -match '—').Count
$enDashCount = ($content -match '–').Count
Write-Output "Em-dashes found: $emDashCount"
Write-Output "En-dashes found: $enDashCount"
Write-Output "Total dash violations: $($emDashCount + $enDashCount)"

# Check word counts per station
$stations = @('Station G01','Station G02','Station G03','Station G04')
foreach ($s in $stations) {
    $idx = $content.IndexOf($s)
    $nextIdx = $content.Length
    foreach ($other in $stations) {
        if ($other -ne $s) {
            $oIdx = $content.IndexOf($other, $idx + 1)
            if ($oIdx -ge 0 -and $oIdx -lt $nextIdx) { $nextIdx = $oIdx }
        }
    }
    $stationText = $content.Substring($idx, $nextIdx - $idx)
    $words = ($stationText -split '\s+').Where({ $_ -match '\w' }).Count
    Write-Output "${s}: $words words"
}

# Check SVG font sizes
$fontSizes = ($content -match 'font-size="(\d+)px"').Count
Write-Output "SVG font-size declarations found: $fontSizes"

# Check sentence lengths (rough)
$textOnly = $content -replace '<[^>]+>',' ' -replace '&[a-z]+;',' '
$sentences = $textOnly -split '[.!?]+' | Where-Object { $_.Trim().Length -gt 0 }
$maxLen = 0
$longSentences = @()
foreach ($sent in $sentences) {
    $len = ($sent -split '\s+').Where({ $_ -match '\w' }).Count
    if ($len -gt $maxLen) { $maxLen = $len }
    if ($len -gt 45) { $longSentences += "$len words: $($sent.Trim().Substring(0,50))..." }
}
Write-Output "Maximum sentence length: $maxLen words"
Write-Output "Sentences over 45 words: $($longSentences.Count)"
foreach ($ls in $longSentences) { Write-Output "  $ls" }