import win32gui
import win32process
import subprocess

def get_proc_info(hwnd):
    _, pid = win32process.GetWindowThreadProcessId(hwnd)
    print(f"HWND {hwnd} -> PID {pid}")
    cmd = f'powershell -Command "Get-CimInstance Win32_Process -Filter \\"ProcessId = {pid}\\" | Select-Object CommandLine"'
    res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    print("  CommandLine:", res.stdout.strip())

for h in [2294368, 131318]:
    get_proc_info(h)
