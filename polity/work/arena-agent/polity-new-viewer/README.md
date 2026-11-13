# Polity New read-only blueprint viewer

A small local preview over the existing `polity-New/01-blueprints/BLUEPRINT-COVERAGE-MANIFEST-01.json`. It computes the number of manifest chapter and subtopic paths present at request time, displays the manifest's own status labels, opens existing Markdown as readable source text, links to selected analysis and copy-ready agent assignments, and shows the 01B Charter Acts SVG prototype. No credentials, remote commands, agents, comments, live AI conversations or audit approvals are involved.

## Run

From the repository root, with Python 3.9 or later:

```text
python3 polity/work/arena-agent/polity-new-viewer/server.py --port 8080
```

Open the platform's forwarded port 8080. In a local desktop browser on the same computer, use `http://localhost:8080/`. Stop with Ctrl+C. The preview binds to all interfaces for sandbox forwarding; use it only on a trusted network. The server is read-only and serves only allowlisted Markdown paths and the one prototype, not the repository root or credential files. It does not authenticate users, so do not expose it as a public production service.

## Interpret the numbers

A manifest entry or existing file is not completed research. The manifest is a tracked snapshot with its own revision, labels and missing-path definitions; other blueprint collections are not in these counts. Neither draft existence nor an agent report is independent evidence or an acceptance decision. The user-reported Economy and English results are displayed as reports, not independently rerun results. User-supplied reports and repository review documents may disagree; open each artifact and verify before integrating.

## Tests

```text
python3 -m unittest discover -s polity/work/arena-agent/polity-new-viewer -p 'test_*.py' -v
python3 tools/nodash.py /absolute/path/to/polity/work/arena-agent/polity-new-viewer/README.md /absolute/path/to/polity/work/arena-agent/polity-new-viewer/AGENT-ASSIGNMENTS.md /absolute/path/to/polity/work/arena-agent/polity-new-viewer/server.py
```

No browser or screen-reader test is implied by these checks. This utility is an index, not the proposed full three-pane orchestration platform. Agent assignments are prepared, not automatically dispatched. See `AGENT-ASSIGNMENTS.md` for the chapter-level pilot, safe handoff and isolated output paths.
