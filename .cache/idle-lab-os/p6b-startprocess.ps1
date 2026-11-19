$ErrorActionPreference = "Continue"
$here = "C:\Users\AkshatSinha\Documents\avd\mppsc avd\.cache\idle-lab-os"
$py = "C:\Users\AkshatSinha\AppData\Local\Python\pythoncore-3.14-64\python.exe"
$sc = Join-Path $here "hb.py"

$p = Start-Process -FilePath $py -ArgumentList @("`"$sc`"", "t6sp") -WindowStyle Hidden -PassThru
Write-Output ("STARTPROCESS_PID=" + $p.Id)
Start-Sleep -Seconds 13
Write-Output ("HAS_EXITED_INSIDE_LAUNCHER=" + $p.HasExited)
Write-Output "HOST_EXITING"
