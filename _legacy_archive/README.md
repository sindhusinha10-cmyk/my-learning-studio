# _legacy_archive

ARCHIVED. DO NOT RUN. DO NOT IMPORT. DO NOT RESTORE INTO ACTIVE PATHS.

Everything in this directory was moved here with `git mv` so that file history is
preserved. These apps are dead. They are kept only as historical evidence of what
existed before the canonical stack was locked.

## Contents

- `webapp/` - old Next.js StudyForge app (formerly port 3000).
- `polity-portal/app.py` - old FastAPI polity portal (formerly `subjects/polity/app.py`, port 8095).
- `step0_backend/` - old standalone Step 0 backend (formerly `paper new nov/backend/step0_backend/`).
- `auditor3-coordination/` - old coordination server (formerly `work/researcher-2/auditor3-coordination/`).
- `frontend/HomeView.jsx` - retired legacy home view (formerly `paper new nov/frontend/src/views/HomeView.jsx`).

## Why this exists

Agents kept starting deprecated servers and shipping the retired HomeView chunk.
The canonical stack is now locked:

- ONLY Canonical Server: `paper new nov/step0/server.py` on Port `8089`.
- ONLY Canonical UI: `paper new nov/frontend/src/studio_v2/` served at `http://localhost:8089/#/home`.

If you believe something here must be revived, raise it with the Owner first.
Do not run, import, or copy any of these files into an active path.

## Notes

- `webapp/node_modules` and `webapp/.next` were deliberately NOT moved. They remain
  at `webapp/node_modules` and `webapp/.next` and are gitignored.
- `__pycache__` directories were deliberately NOT moved.
