import subprocess

cmd = 'powershell -NoProfile -Command "Get-CimInstance Win32_Process -Filter \\"ProcessId = 12464 OR ProcessId = 19648\\" | Select-Object ProcessId, CommandLine | Format-List"'
res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
print(res.stdout)
