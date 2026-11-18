"""
tools/chief_watchdog.py

Zero-token watchdog scanner for failover incidents across:
- DeepAI AVD
- DeepAI Legion
- Kilo CTO
- Cline

Scans work/topics/history-modern/incidents/FAILOVER-INCIDENT-LEDGER.md for active PENDING_CHIEF_INTERVENTION entries.
Exits 0 if clean.
Exits 2 if an unresolved incident requires Chief intervention.
"""

import os
import sys
import re

LEDGER_PATH = os.path.join("work", "topics", "history-modern", "incidents", "FAILOVER-INCIDENT-LEDGER.md")

def check_incidents():
    if not os.path.exists(LEDGER_PATH):
        print(f"[*] Ledger not found at {LEDGER_PATH}. Assuming clean state.")
        return 0

    with open(LEDGER_PATH, "r", encoding="utf-8") as f:
        lines = f.readlines()

    in_active_section = False
    active_incidents = []

    for line in lines:
        if "## Active Incidents Log" in line:
            in_active_section = True
            continue
        if "## Incident Reporting Format" in line:
            in_active_section = False
            break
        if in_active_section and "PENDING_CHIEF_INTERVENTION" in line:
            active_incidents.append(line.strip())

    if active_incidents:
        print(f"[!] WATCHDOG ALERT: {len(active_incidents)} incident(s) require Chief intervention!")
        print(f"[!] Review: {LEDGER_PATH}")
        return 2
    else:
        print("[+] Watchdog clean: Zero pending incidents across DeepAI AVD, DeepAI Legion, Kilo CTO, and Cline.")
        return 0

if __name__ == "__main__":
    sys.exit(check_incidents())
