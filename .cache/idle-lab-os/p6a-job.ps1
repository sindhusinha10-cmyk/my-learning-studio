$ErrorActionPreference = "Continue"
$here = "C:\Users\AkshatSinha\Documents\avd\mppsc avd\.cache\idle-lab-os"
$log  = Join-Path $here "heartbeat.log"

$sb = {
    param($log, $pidfile)
    Set-Content -Path $pidfile -Value ($PID)
    while ($true) {
        $line = "{0} pid={1} tag=t6job" -f (Get-Date -Format "yyyy-MM-ddTHH:mm:ss"), $PID
        Add-Content -Path $log -Value $line
        Start-Sleep -Seconds 3
    }
}
$job = Start-Job -ScriptBlock $sb -ArgumentList $log, (Join-Path $here "hb-t6job.pid")
Start-Sleep -Seconds 13
Write-Output ("JOB_ID=" + $job.Id)
Write-Output ("JOB_STATE=" + $job.State)
Write-Output ("JOB_CHILD_PID=" + (Get-Content (Join-Path $here "hb-t6job.pid") -ErrorAction SilentlyContinue))
Write-Output "HOST_EXITING"
