#!/usr/bin/env bash
# Called at end of the LAUNCH shell, before it exits. Records t0 + baseline.
R="$1"; D="C:/Users/AkshatSinha/Documents/avd/mppsc avd/.cache/idle-lab-proc"; cd "$D" || exit 1
date +%s > "$R.t0"; wc -l < heartbeat.log > "$R.base" 2>/dev/null || echo 0 > "$R.base"
echo "marked t0=$(cat $R.t0) base=$(cat $R.base)"
