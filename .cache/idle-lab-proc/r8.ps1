$dir = "C:\Users\AkshatSinha\Documents\avd\mppsc avd\.cache\idle-lab-proc"
$p = Start-Process -FilePath "python" -ArgumentList "heartbeat.py","R8" -WorkingDirectory $dir -WindowStyle Hidden -PassThru
"ps_child_id=$($p.Id)" | Out-File -FilePath "$dir\ps.R8.out" -Encoding ascii
