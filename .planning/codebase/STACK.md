# Technology Stack
**Analysis Date:** 2026-11-18

## Languages

**Primary:**
- Python (v3.11 / v3.14) - Backend REST API service (`subjects/polity/app.py`), curriculum catalog engines (`subjects/polity/hierarchical_catalog.py`), PDF extraction pipelines (`canonicalize_and_ocr.py`), and validation test suites (`tools/audit.py`, `tools/figcheck.py`, `tools/teachcheck.py`)
- TypeScript (v5.3.3) - Next.js web application frontend (`webapp/src/app/`, `webapp/src/components/`, `webapp/src/lib/`) for subject monitoring, POC dossiers, and prompt generators
- HTML5 / CSS3 - Canonical static publication format with `@media print` layout styles and embedded SVG diagrams (`polity/book/`, `economy/book/src/`)

**Secondary:**
- JavaScript (Node.js ES Modules / CommonJS) - Webapp configuration and build tooling (`webapp/next.config.js`, `webapp/postcss.config.js`)
- Windows Batch / PowerShell - Local pipeline runners, branch synchronization, and agent task triggers (`run_backend.bat`, `run_webapp.bat`, `agent_workflow.bat`, `push_to_arena.bat`)
- SVG (XML) - Vector diagram representations with mandatory accessible text-twin pairs (`polity/assets/`, `image repo/`, `tools/figkit.py`)

## Runtime

**Environment:**
- Node.js (v24.19.0) - Windows x64 runtime environment for Next.js webapp
- Python (v3.14.7 active system runtime; certified for Python 3.11.2 OD-01 runtime compatibility)

**Package Manager:**
- npm (v11.17.0) - Frontend package management for `webapp/`
  - Lockfile: `webapp/package-lock.json` (present)
- pip (v26.2.1) - Python package management for backend and tools
  - Lockfile: missing (managed via version constraints in `subjects/polity/requirements.txt`)

## Frameworks

**Core:**
- Next.js (v14.2.0) - React App Router framework for the web dashboard (`webapp/`) configured with standalone build output
- React (v18.3.0) & React DOM (v18.3.0) - Component architecture for curriculum dashboards and blueprint viewers
- FastAPI (v0.141.1, requirement `fastapi>=0.110.0,<0.165.0`) - High-performance asynchronous REST API server (`subjects/polity/app.py`)
- Starlette (v1.3.1) - Underlying ASGI toolkit for FastAPI route handling, middleware, and static file mounting

**Testing:**
- Python unittest (standard library) - Unit test framework for ledger verification and speckit audits (`economy/work/tests/test_audit_economy_architecture06.py`, `history/work/tests/test_history_acceptance.py`)
- Pytest (v9.1.1) - Test runner across workspace test suites
- Custom Verification Suites - Dedicated governance audit scripts (`tools/audit.py`, `tools/nodash.py`, `tools/figureaudit.py`, `tools/coverage_audit.py`, `test_backend.py`)

**Build/Dev:**
- Tailwind CSS (v3.4.0) - Utility-first styling framework (`webapp/tailwind.config.ts`)
- PostCSS (v8.4.38) & Autoprefixer (v10.4.19) - CSS post-processing pipeline (`webapp/postcss.config.js`)
- Uvicorn (v0.52.1, requirement `uvicorn>=0.28.0,<0.55.0`) - ASGI web server runner (`run_backend.bat`, `subjects/polity/app.py`)
- TypeScript Compiler (v5.3.3) - Type checking and JSX transpilation (`webapp/tsconfig.json`)

## Key Dependencies

**Critical:**
- Pydantic (v2.13.4, requirement `pydantic>=2.0.0`) - Strict data validation and settings management for FastAPI endpoints (`subjects/polity/app.py`)
- D3 (v7.9.0) - Data visualizations and hierarchy layout rendering (`webapp/package.json`)
- Monaco Editor (v0.48.0) & `@monaco-editor/react` (v4.6.0) - Embedded code and prompt template editor (`webapp/package.json`)
- ReactFlow (v11.11.0) - Flow diagram and visual curriculum node editor (`webapp/package.json`)
- PyMuPDF (`fitz` / `pypdf` v6.15.0) - High-fidelity PDF extraction and page-by-page OCR verification (`canonicalize_and_ocr.py`, `tools/analyze_studyiq_economics.py`)
- PyYAML (v6.0.3) / yaml (v2.4.0) - Structured knowledge base parsing and frontmatter serialization (`tools/build_track_a_kb.py`, `webapp/package.json`)
- Pillow (v12.3.0) - Image processing and dimensions normalization (`tools/unzip_and_organize_images.py`)

**Infrastructure:**
- Lucide React (v0.378.0) - Interface iconography for webapp components (`webapp/package.json`)
- Zustand - Client-side state store for subject and chapter selection (`webapp/node_modules/zustand`)
- clsx (v2.1.0) & tailwind-merge (v2.3.0) - Dynamic and conflict-free class name construction (`webapp/src/lib/utils.ts`)
- CORS Middleware (`fastapi.middleware.cors`) - Cross-origin API request support for Next.js to FastAPI communication
- StaticFiles (`fastapi.staticfiles`) - Serving static book chapters, figures, and asset vaults

## Configuration

**Environment:**
- Configured through system environment variables and local personal access token directory (`pat avd/` or `PAT_AVD_DIR`)
- Key configs: `PYTHONPATH`, `PAT_AVD_DIR`, `COARENA_API_KEY`, `CF_ACCOUNT_ID`, `CF_API_TOKEN`, `OPENROUTER_API_KEY`, `OPENCODE_API_KEY`
- Zero `.env` files committed in version control to prevent secret leakage

**Build:**
- Next.js: `webapp/next.config.js` (enables standalone output, unoptimized images, API reverse proxies for `/api/polity/`, `/api/backend/`, `/fastapi/`, and `/polity-book/` pointing to `http://127.0.0.1:8095`)
- TypeScript: `webapp/tsconfig.json` (configured with ES5 target, path alias `@/*` resolving to `./src/*`, incremental builds)
- Tailwind CSS: `webapp/tailwind.config.ts` (content sources configured for `./src/**/*.{js,ts,jsx,tsx}`)
- PostCSS: `webapp/postcss.config.js` (configured with tailwindcss and autoprefixer plugins)

## Platform Requirements

**Development:**
- Windows 10/11 x64 operating system with PowerShell or Command Prompt
- Node.js 24+ and npm 11+
- Python 3.11+ (system has Python 3.14.7; certified for Python 3.11.2 OD-01 runtime)
- Local filesystem access to curriculum reference archives in `polity/resource/` and `subjects/polity/00-source-vault/`

**Production:**
- Book Publication: Pure static HTML/CSS files with `@media print` styles and SVG diagrams for offline reading and headless Chromium print-to-PDF compilation
- Control Plane Webapp: Node.js standalone runtime (`webapp/.next/standalone`) paired with Python FastAPI ASGI server on port 8095 (`subjects/polity/app.py`)

---

*Stack analysis: 2026-11-18*
