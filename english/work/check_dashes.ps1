$content = Get-Content 'f:\Code by Akshat\mppsc\english\book\src\01-grammar-foundations.html' -Encoding UTF8 -Raw
$emDash = [char]0x2014
$enDash = [char]0x2013
$emCount = 0
$enCount = 0
foreach ($c in $content.ToCharArray()) {
    if ($c -eq $emDash) { $emCount++ }
    if ($c -eq $enDash) { $enCount++ }
}
Write-Output "Em-dashes (U+2014): $emCount"
Write-Output "En-dashes (U+2013): $enCount"
if ($emCount -eq 0 -and $enCount -eq 0) {
    Write-Output "PASS: Zero-dash rule satisfied"
} else {
    Write-Output "FAIL: Dash violations found"
}