import subprocess, json

script = """
Get-Process | Where-Object { $_.ProcessName -like "*DeepAI*" -or $_.ProcessName -like "*Kilo*" } | ForEach-Object {
    [PSCustomObject]@{
        Id = $_.Id
        ProcessName = $_.ProcessName
        Path = $_.Path
    }
} | ConvertTo-Json
"""

out = subprocess.check_output(["powershell", "-NoProfile", "-Command", script]).decode()
print(out)
