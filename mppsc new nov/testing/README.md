# MPPSC Factory Studio: Comprehensive Testing Suite & Strategy

Location: `mppsc new nov/testing/`

## 1. Testing Types & Frameworks

| Test Type | Scope | Framework / Tool | Command |
| :--- | :--- | :--- | :--- |
| **Unit & Module Tests** | Step 0-5 Python logic, DB migrations, checkers, vault | `pytest` (`step0/.venv`) | `& "mppsc new nov\step0\.venv\Scripts\python.exe" -m pytest "mppsc new nov" -q` |
| **API Contract & Security** | `127.0.0.1` binding, `X-Step0-Token` CSRF, Step 0-5 routes | `pytest` + `urllib`/`httpx` | `& "mppsc new nov\step0\.venv\Scripts\python.exe" -m pytest "mppsc new nov/testing/test_api_contract.py" -q` |
| **Frontend Build & Lint** | React 19 + Vite + Tailwind + Lucide + Framer Motion | `npm` / `vite` | `Set-Location "mppsc new nov/frontend"; npm run build` |
| **UI & E2E Browser Tests** | Matte Light/Dark toggle, Step 0-5 navigation, console errors | `Playwright` / `step0/test_browser.cjs` | `node "mppsc new nov/step0/test_browser.cjs"` |
| **Typography & Hygiene** | Zero `U+2013` / `U+2014` dashes on all surfaces | `tools/nodash.py` | `python tools/nodash.py "mppsc new nov/"` |
| **Print & Visual Proof** | Static HTML reading (JS disabled), A4 `@media print`, PDF | `WeasyPrint` / Edge headless | `step4/pdf_proof.py` |

## 2. E2E Manual / Automated Verification Checklist
1. Open `http://127.0.0.1:8089/` -> verify `227/229` MDs, Matte Light/Dark toggle, zero console errors.
2. **Settings -> AI Setup:** Unlock `secrets.enc` -> verify free models load -> test **AI Diff Check** on a book.
3. **Step 1 -> Step 2:** Merge TOC -> Accept as `Owner` -> Run Step 2 Build -> Verify `STEP1_NOT_ACCEPTED` gate blocks before acceptance and passes after.
4. **Step 3 -> Step 4 -> Step 5:** Generate chapter -> Run Checkers -> Iterate Rounds 1-4 -> Select Visual Options -> Assemble Book -> Render PDF Proof -> Verify `HELD_STEP3` until Owner Sign-off.
