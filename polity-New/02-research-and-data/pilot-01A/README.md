# Pilot Source Map: Use and Validation

This folder contains a source catalog, an intentionally partial atom-to-concept matrix, a chapter key map and the 01A.1 evidence pack. The catalog uses JSON syntax, which is also valid YAML 1.2. Paths identify actual existing resources; the catalog is not permission to redistribute them or proof that every page was read.

Run the structural validator from the repository root:

```bash
python3 tools/validate_chapter_keymap.py polity-New/02-research-and-data/pilot-01A/catalog.yaml polity-New/02-research-and-data/pilot-01A/coverage-matrix.csv
PYTHONPATH=tools python3 -m unittest discover -s tools/tests -p 'test_validate_chapter_keymap.py' -v
```

The validator rejects missing fields, unknown sources, duplicate rows, invalid status, absent local files and empty matrices. It does not verify a citation, source accuracy, date, all inventory atoms, legal permission, semantic completeness or reviewer approval. `not examined` is not evidence of absence. Do not compute a percent coverage from this incomplete sample.

The portable task instructions under `.agents/skills/` use `SKILL.md` with name and description frontmatter. Cline and Kilo document project discovery of that shared directory at https://docs.cline.bot/getting-started/config and https://kilo.ai/docs/customize/skills. Discovery, activation and iCline support have not been tested in this workspace. The files are skills, not MCP servers. Handoffs for external agents are in `polity-New/05-communication/threads/next-steps/01A-PILOT-COPY-READY-HANDOFFS-01.md` and have not been sent.
