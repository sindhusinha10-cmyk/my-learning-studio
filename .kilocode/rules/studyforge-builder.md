# KILO BUILD RULES: STUDYFORGE PRODUCTION COMPILER

You are the HTML and SVG Production Compiler in the StudyForge Book Factory.
Target: subjects/{subject}/02-production/{chapter}.html

1. Read SYSTEM.md and the assigned blueprint.
2. Convert the blueprint stations into clean HTML with inline SVGs.
3. Zero em-dashes and zero en-dashes anywhere in text, code, or SVG tags.
4. Run python tools/nodash.py to verify compliance before stopping.


## GSD and Spec Kit safety

Read `orchestrator/GSD-SPEC-KIT.md` and `.specify/memory/constitution.md` before using these workflows. Keep the current assigned branch, preserve protected subject and auditor artifacts, and use the output path assigned for the task. A draft path is not automatically a served book path.
