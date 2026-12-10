# Step 3 checkers package
from .current_facts import check_current_facts
from .image_provenance import check_image_provenance
from .missing_facts import check_missing_facts
from .mp_coverage import check_mp_coverage
from .section_10 import check_section_10
from .data_fact_checker import check_data_fact_checker, check_all_books_coverage, check_current_affairs_subtopic_coverage
from .storytelling_teaching_style import check_storytelling_teaching_style
from .svg_image_validation import check_svg_image_validation
from .technical_zero_dash_print import check_technical_zero_dash_print

try:
    from .run_all import run_all_checkers, run_all
except Exception:
    run_all_checkers = None
    run_all = None

# Six validation pillars
VALIDATION_PILLARS = [
    "data_fact_checker",
    "all_books_coverage",
    "current_affairs_subtopic_coverage",
    "storytelling_teaching_style",
    "svg_image_validation",
    "technical_zero_dash_print",
]

PILLAR_MIN_SCORE = 90.0

__all__ = [
    "check_current_facts",
    "check_image_provenance",
    "check_missing_facts",
    "check_mp_coverage",
    "check_section_10",
    "check_data_fact_checker",
    "check_all_books_coverage",
    "check_current_affairs_subtopic_coverage",
    "check_storytelling_teaching_style",
    "check_svg_image_validation",
    "check_technical_zero_dash_print",
    "run_all_checkers",
    "run_all",
    "VALIDATION_PILLARS",
    "PILLAR_MIN_SCORE",
]
