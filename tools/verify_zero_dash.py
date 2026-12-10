import sys
from pathlib import Path

files_to_check = [
    "paper new nov/step2/passage_collector.py",
    "paper new nov/step2/ourdata_builder.py",
    "paper new nov/step2/service.py",
    "paper new nov/step2/tests/test_passage_collector.py",
    "paper new nov/step2/tests/test_ourdata_builder.py",
    "paper new nov/step2/tests/test_service.py",
    ".planning/phases/09-step3-teacher-writing/09-SPEC.md",
    ".planning/phases/09-step3-teacher-writing/09-PLAN.md",
    "paper new nov/prompts/step3-writing-prompt.md",
    "paper new nov/step0/server.py",
]

em_dash = "\u2014"
en_dash = "\u2013"
total_em = 0
total_en = 0

for filepath in files_to_check:
    path = Path(filepath)
    if not path.exists():
        print(f"MISSING: {filepath}")
        continue
    content = path.read_text(encoding="utf-8", errors="replace")
    em_count = content.count(em_dash)
    en_count = content.count(en_dash)
    total_em += em_count
    total_en += en_count
    status = "PASS" if em_count == 0 and en_count == 0 else "FAIL"
    print(f"{status}: {filepath} (em={em_count}, en={en_count})")

print()
print(f"TOTAL em-dash: {total_em}, TOTAL en-dash: {total_en}")
if total_em == 0 and total_en == 0:
    print("RESULT: PASS - Zero em-dashes and zero en-dashes")
else:
    print("RESULT: FAIL - Dash characters found")