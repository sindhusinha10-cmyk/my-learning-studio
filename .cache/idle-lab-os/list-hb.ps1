Get-CimInstance Win32_Process | Where-Object { $_.Name -eq "python.exe" -and $_.CommandLine -like "*hb.py*" } | ForEach-Object {
    "{0}  {1}" -f $_.ProcessId, $_.CommandLine
}
