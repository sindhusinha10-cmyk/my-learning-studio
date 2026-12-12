import sys

# The polity FastAPI portal (port 8095) has been decommissioned and archived to
# _legacy_archive/polity-portal/app.py.
# The archived copy is history only: it must never be imported, started or restored.
# This smoke script therefore has no live backend left to exercise, so it fails fast
# with a clear message instead of silently reporting a pass.

ARCHIVED_PORTAL = "_legacy_archive/polity-portal/app.py"

print("ARCHIVED: the polity portal was decommissioned and must not be run.")
print("Archived copy (history only, do not execute): " + ARCHIVED_PORTAL)
print("The only canonical server is paper new nov/step0/server.py on port 8089.")
sys.exit(1)
