$content = Get-Content 'f:\Code by Akshat\mppsc\english\book\src\01-grammar-foundations.html' -Encoding UTF8 -Raw
# Strip HTML tags and entities
$text = $content -replace '<[^>]+>',' ' -replace '&[a-z]+;',' ' -replace '\s+',' '
# Split into sentences
$sentences = $text -split '[.!?]+' | Where-Object { $_.Trim().Length -gt 5 }
$maxLen = 0
$longSentences = @()
foreach ($sent in $sentences) {
    $words = $sent -split '\s+'
    $len = $words.Count
    if ($len -gt $maxLen) { $maxLen = $len; $maxSent = $sent.Trim() }
    if ($len -gt 45) { $longSentences += "$len words: $($sent.Trim().Substring(0,80))..." }
}
Write-Output "Max sentence length: $maxLen words"
Write-Output "Max sentence: $maxSent"
Write-Output "Sentences over 45 words: $($longSentences.Count)"
foreach ($ls in $longSentences) { Write-Output "  $ls" }