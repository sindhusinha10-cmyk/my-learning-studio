# Baseline Webapp Build Observation

Status: OBSERVED, NOT A STATIC-PAGE BUILD PROOF

Date: 2026-11-17T23:40:24Z

Workspace: `F:/Code by Akshat/mppsc deepai`

Branch: `arena/deepai-master-factory`

Revision: `350bdf3b326b92f4402890481fad206a845c2c5c`

Working tree at observation: no tracked changes under `webapp/`

Command:

```text
cd webapp
npm run build
```

Observed result: success.

Observed output:

```text
forge-webapp@1.0.0 build
next build
Compiled successfully
Linting and checking validity of types
Generating static pages (4/4)
```

`webapp/package-lock.json` SHA-256 at observation: `8263131d9e325e59b0a720c0b8e233f64123617858abd7f9fbf999bd4fee3e55`

## What this proves

The existing Next.js webapp compiled and built at the recorded local revision with the recorded lockfile. No tracked webapp file was changed for this observation.

## What this does not prove

- It does not prove the 1858 static page builds or is integrated.
- It does not prove the Studio route exists.
- It does not prove the static reader copy or hash check works.
- It does not prove print, greyscale, offline, screen-reader or keyboard behavior.
- It does not close test X12, which remains `NOT RUN` for the static page or an integrated reader.

This observation is bound to the revision above and must not be reused for a different revision.
