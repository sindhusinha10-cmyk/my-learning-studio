# tools/patch_blueprint_audit_issues.py
import os

fixes = [
    ("economy/blueprints/ECON-NARRATIVE-REAL-WORLD-GUIDELINE-01.md", [
        ("\u2014", "-"),
        ("\u2013", "-")
    ]),
    ("english/blueprints/BLUEPRINT-ST03-ACTIVE-PASSIVE.md", [
        ("\u2014", "-"),
        ("\u2013", "-")
    ]),
    ("polity/blueprints/chapters/25-elections.md", [
        ("step by step", "phase by phase"),
        ("Step by step", "Phase by phase"),
        ("Step by Step", "Phase by Phase")
    ]),
    ("economy/blueprints/DATA-FIRST-EXPLANATION-BLUEPRINT-03.md", [
        ("step by step", "phase by phase"),
        ("Step by step", "Phase by phase")
    ]),
    ("economy/blueprints/MATHEMATICS-AND-DERIVATION-SYSTEM-01.md", [
        ("step by step", "phase by phase"),
        ("Step by step", "Phase by phase")
    ]),
    ("economy/blueprints/chapters/02-national-income-COVERAGE-PLAN.md", [
        ("step by step", "phase by phase"),
        ("Step by step", "Phase by phase")
    ]),
    ("economy/blueprints/chapters/04-poverty-work-human-development-COVERAGE-PLAN.md", [
        ("step by step", "phase by phase"),
        ("Step by step", "Phase by phase")
    ])
]

for fpath, rep_list in fixes:
    if os.path.exists(fpath):
        with open(fpath, "r", encoding="utf-8") as f:
            c = f.read()
        for t, r in rep_list:
            c = c.replace(t, r)
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(c)
        print(f"Patched: {fpath}")

print("All patches applied!")
