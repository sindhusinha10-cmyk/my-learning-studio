#!/usr/bin/env bash
# Independent verification shell. Usage: verify.sh <route> [wait_seconds]
# MSYS NOTE: tasklist switches MUST be written //FI //FO //NH or MSYS rewrites them as paths.
R="$1"; W="${2:-10}"
D="C:/Users/AkshatSinha/Documents/avd/mppsc avd/.cache/idle-lab-proc"
cd "$D" || exit 1
echo "== VERIFY ($R) independent shell pid=$$ =="
PID=""; [ -f "pid.$R.txt" ] && PID=$(cat "pid.$R.txt")
T0=$(cat "$R.t0" 2>/dev/null || echo 0); BASE=$(cat "$R.base" 2>/dev/null || echo 0)
echo "launch_epoch=$T0 baseline_lines=$BASE subject_pid=${PID:-NONE}"
echo "sleeping ${W}s in THIS shell..."; sleep "$W"
echo "--- (a) tasklist //FI \"PID eq ${PID:-0}\" ---"
TL=$(MSYS_NO_PATHCONV=1 tasklist /FI "PID eq ${PID:-0}" /FO CSV /NH 2>&1); echo "$TL"
ALIVE=NO
if [ -n "$PID" ] && echo "$TL" | grep -qE "^\"[^\"]+\",\"$PID\","; then ALIVE=YES; fi
echo "--- (b) heartbeat.log ---"
TOTAL=$(wc -l < heartbeat.log 2>/dev/null || echo 0)
echo "total_lines=$TOTAL baseline=$BASE  now_epoch=$(date +%s)"
echo "last 3:"; tail -3 heartbeat.log 2>/dev/null
LAST_TS=$(tail -1 heartbeat.log 2>/dev/null | cut -d' ' -f1)
LAST_EPOCH=$(date -d "$LAST_TS" +%s 2>/dev/null || echo 0)
echo "last_line_epoch=$LAST_EPOCH launch_epoch=$T0 (must be > launch)"
ADV=NO
if [ "$LAST_EPOCH" -gt "$T0" ] 2>/dev/null && [ "$TOTAL" -gt "$BASE" ] 2>/dev/null; then ADV=YES; fi
echo "ALIVE_FROM_INDEPENDENT_SHELL=$ALIVE  HEARTBEAT_ADVANCED=$ADV"
if [ "$ALIVE" = YES ] && [ "$ADV" = YES ]; then echo "VERDICT=ALIVE"; else echo "VERDICT=DEAD"; fi
