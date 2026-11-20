import subprocess

cmd = 'powershell -NoProfile -Command "Get-CimInstance Win32_Process -Filter \\"Name LIKE \'DeepAI%\'\\" | Select-Object ProcessId, ParentProcessId, CommandLine | Format-Table -AutoSize"'
res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
print(res.stdout)
