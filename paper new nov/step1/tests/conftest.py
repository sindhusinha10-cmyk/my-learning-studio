"""Conftest for step1 tests: ensure step1/ is on sys.path for `import service`."""
import sys
from pathlib import Path

# Ensure step1/ (not step1/tests/) is importable so `import service` resolves
# to step1/service.py (which defines COVERAGE_MIN_PCT and GAP_SHARE_MAX_PCT)
# even when step2/ or other directories are also on sys.path.
_STEP1 = Path(__file__).resolve().parents[1]
if str(_STEP1) not in sys.path:
    sys.path.insert(0, str(_STEP1))
