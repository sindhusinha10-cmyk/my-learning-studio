# tools/test_catalog_verify.py
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from subjects.polity.hierarchical_catalog import CHAPTERS_CATALOG, TOPICS_CATALOG, SUBTOPICS_CATALOG, SUBATOMIC_ATOMS_ENRICHED

print("Chapters count:", len(CHAPTERS_CATALOG))
ch1 = CHAPTERS_CATALOG.get("01", {})
print("Ch 01 title:", ch1.get("title"))
print("Ch 01 topics count:", len(ch1.get("topics", [])))

ch1_topics = [k for k, v in TOPICS_CATALOG.items() if v.get("chapter_id") == "01"]
print("Ch 01 topics in TOPICS_CATALOG:", ch1_topics)

ch1_subtopics = [k for k, v in SUBTOPICS_CATALOG.items() if v.get("chapter_id") == "01"]
print(f"Ch 01 subtopics count in SUBTOPICS_CATALOG: {len(ch1_subtopics)}")
print("Ch 01 subtopics keys:", ch1_subtopics)

ch1_atoms = [k for k, v in SUBATOMIC_ATOMS_ENRICHED.items() if v.get("chapter_id") == "01"]
print(f"Ch 01 atoms count in SUBATOMIC_ATOMS_ENRICHED: {len(ch1_atoms)}")

# Test options in first subtopic
sub1 = SUBTOPICS_CATALOG.get("01.1.1", {})
print("01.1.1 options:", [o["id"] + ": " + o["name"] for o in sub1.get("options", [])])
print("01.1.1 models:", list(sub1.get("models", {}).keys()))
