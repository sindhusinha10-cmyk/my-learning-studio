import subprocess

for pid in [17884, 5936]:
    cmd = f'powershell -NoProfile -Command "Get-CimInstance Win32_Process -Filter \\"ProcessId = {pid}\\" | Select-Object ProcessId, CommandLine | Format-List"'
    res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    print(f"=== PID {pid} ===")
    print(res.stdout)
