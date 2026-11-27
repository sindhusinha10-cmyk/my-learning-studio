# -*- coding: utf-8 -*-
"""Merge Lane 4 Step 1 locators into the MH-13..MH-16 chapter records.

Reads work/factory/evidence/lane4/LANE4-STEP1-LOCATORS.json (produced by
lane4_step1_locator.py) and writes a step1_gap_closure block into each
data/modern-history/v2/mh-1x/c1-source-map.json plus the honest status
fields in step1-validation.json. Existing record content is preserved.

Usage: python work/factory/tools/lane4_step1_merge.py
"""
import json
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

LOCATORS = "work/factory/evidence/lane4/LANE4-STEP1-LOCATORS.json"
DATA = "data/modern-history/v2/%s/c1-source-map.json"
VALID = "data/modern-history/v2/%s/step1-validation.json"

CHAPTER_TITLE = {
    "MH-13": "Simon Commission, Poorna Swaraj and Civil Disobedience (1927-1934)",
    "MH-14": "GOI Act 1935, Congress Ministries and the Tripuri Crisis (1935-1939)",
    "MH-15": "Second Phase Revolutionaries, Left, Peasant, Tribal and Labour Movements (1920-1945)",
    "MH-16": "World War II, Cripps Mission, Quit India 1942 and Parallel Governments (1939-1944)",
}

# Which book units each chapter actually uses. Shared units are marked below.
LANE_MAP = {
    "MH-13": {"spectrum_2017": [17, 18, 19], "banerjee_dube": [8], "tn_class12": [16],
              "udaan_2021": [12, 13]},
    "MH-14": {"spectrum_2017": [20, 21, 26], "banerjee_dube": [8, 9], "tn_class12": [19],
              "udaan_2021": [13]},
    "MH-15": {"spectrum_2017": [17, 31, 32], "banerjee_dube": [9], "tn_class12": [],
              "udaan_2021": [17]},
    "MH-16": {"spectrum_2017": [22, 23], "banerjee_dube": [10], "tn_class12": [16],
              "udaan_2021": [14]},
}

SHARED = {
    ("banerjee_dube", 8): ["MH-13", "MH-14"],
    ("tn_class12", 16): ["MH-13", "MH-16"],
    ("udaan_2021", 13): ["MH-13", "MH-14"],
    ("spectrum_2017", 17): ["MH-13", "MH-15"],
}

BOOK_KEY = {"spectrum_2017": "chapters", "banerjee_dube": "chapters",
            "tn_class12": "lessons", "udaan_2021": "chapters"}

OCR_PENDING = [
    {"source": "history/resource/modern/B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf",
     "state": "OCR_PENDING", "observed": "616 sheets; about 73 characters of text per sheet, so the body is image only",
     "opens": ["MH-13", "MH-14", "MH-15", "MH-16"]},
    {"source": "history/resource/modern/NCERT_Class_12_History_Part3_Modern.pdf",
     "state": "OCR_PENDING", "observed": "Latin header reads, body is custom-coded glyphs and not readable text",
     "theme_needed": "Theme 13, Mahatma Gandhi and the Nationalist Movement, the body of the theme",
     "opens": ["MH-13", "MH-14", "MH-16"]},
    {"source": "history/resource/modern/10.ModernHistory-1927-35supM.pdf",
     "state": "OCR_PENDING", "observed": "29 sheets, zero text on every sampled sheet", "opens": ["MH-13"]},
    {"source": "history/resource/modern/11.ModernHistory-1935-47supM.pdf",
     "state": "OCR_PENDING", "observed": "30 sheets, zero text on every sampled sheet", "opens": ["MH-14", "MH-16"]},
    {"source": "history/resource/modern/15.tribalandpeasantsrevolt.pdf",
     "state": "OCR_PENDING", "observed": "2 sheets, zero text on every sampled sheet", "opens": ["MH-15"]},
]

BLOCKED = [
    {"source": "history/resource/mp_gk/",
     "state": "BLOCKED_MISSING_CORPUS",
     "observed": "the directory is absent from this checkout and from the squad branch tree",
     "unserved_topics": ["1930 Jungle Satyagraha", "1931 Charan Paduka incident",
                         "1938 CP and Berar Khare ministry crisis", "1939 Tripuri Congress session",
                         "1942 MP Quit India movement"],
     "opens": ["MH-13", "MH-14", "MH-16"]},
]


def printed_span(unit):
    vals = [m["printed"] for m in unit["sheet_printed_map"] if m["printed"]]
    flat = []
    for v in vals:
        if isinstance(v, list):
            flat.extend(v)
        else:
            flat.append(v)
    if not flat:
        return None
    return [min(flat), max(flat)]


def slim_unit(unit, book):
    verified = sum(1 for m in unit["sheet_printed_map"] if m["printed"])
    out = {
        "unit": unit["unit"],
        "title_as_mapped": unit["title_as_mapped"],
        "printed_start_mapped": unit["printed_start_mapped"],
        "opening_pdf_sheet": unit["opening_pdf_sheet"],
        "sheet_span": unit["sheet_span_used"],
        "printed_span_observed": printed_span(unit),
        "opening_observed_printed": unit["opening_observed"]["printed"],
        "sheets_with_verified_printed_page": "%d/%d" % (verified, len(unit["sheet_printed_map"])),
    }
    obs = unit["opening_observed"].get("printed")
    pair = unit["opening_observed"].get("printed_pair")
    if book == "tn_class12":
        out["printed_start_provenance"] = ("OBSERVED_PAIR_ON_OPENING_SHEET"
                                           if pair and unit["printed_start_mapped"] in pair
                                           else "FROM_BOOK_MAP_CONTENTS_NOT_PRINTED_ON_SHEET")
    else:
        out["printed_start_provenance"] = ("OBSERVED_ON_OPENING_SHEET"
                                           if obs == unit["printed_start_mapped"]
                                           else "FROM_BOOK_MAP_CONTENTS_NOT_PRINTED_ON_SHEET")
    if book == "tn_class12":
        out["opening_observed_printed_pair"] = pair
        out["two_up_note"] = "both printed pages of the sheet are recorded, never a computed page"
    if unit.get("subsection_note"):
        out["subsection_note"] = unit["subsection_note"]
    if unit["sections"]:
        out["sections"] = unit["sections"]
    anchors = {}
    for term, hit in unit["anchor_terms"].items():
        anchors[term] = {
            "n_pages": hit["n_pages"],
            "first_locations": hit["first_locations"][:4],
        }
    out["anchor_terms"] = anchors
    return out


def build_block(chapter_id, locators, books):
    block = {
        "pass": "LANE4-SQUAD-5-4-GAP-CLOSURE-01",
        "chapter_id": chapter_id,
        "chapter_title": CHAPTER_TITLE[chapter_id],
        "stage": "STEP1",
        "status": "RESULT_READY_PRODUCER_SIDE",
        "independent_acceptance": "PENDING",
        "step2_started": False,
        "baseline": "origin/arena/squad-5-4-modern-history ab3c805f, extended on the same squad branch",
        "method": ("pypdf text layer read sheet by sheet inside each chapter span; printed page and PDF sheet "
                   "recorded together; no printed page derived from an offset except the constant "
                   "Banerjee-Dube offset of +16 already in BOOK-MAP Revision 2"),
        "extractor": "work/factory/tools/lane4_step1_locator.py",
        "evidence_file": "work/factory/evidence/lane4/LANE4-STEP1-LOCATORS.json",
        "books": {},
        "ocr_pending": [],
        "blocked_missing_corpus": [],
        "limits": [
            "A located heading or term is a position, not a fact and not a summary.",
            "No passage was read for meaning in this pass, so nothing here supports a claim yet.",
            "Heading capture from bold runs can merge two columns in the Tamil Nadu and Udaan files; Spectrum 2017 headings are single column.",
            "Banerjee-Dube prints no subsection heading in its body text layer, so subsection locators for that book are thematic anchors only.",
        ],
    }
    for book, units in LANE_MAP[chapter_id].items():
        src = locators["books"][book]
        pool = src.get(BOOK_KEY[book], [])
        picked = [slim_unit(u, book) for u in pool if u["unit"] in units]
        for p in picked:
            shared = SHARED.get((book, p["unit"]))
            if shared:
                p["shared_across"] = shared
        block["books"][book] = {
            "file": src["file"],
            "pdf_sheets": src["pdf_sheets"],
            "locator_unit": src["locator_unit"],
            "heading_capture": src["heading_capture"],
            "units": picked,
        }
    block["ocr_pending"] = OCR_PENDING
    block["blocked_missing_corpus"] = BLOCKED
    block["gaps_closed_this_pass"] = ["Spectrum 2017", "Banerjee-Dube", "TN Class 12", "Udaan 2021"]
    block["gaps_remaining"] = [
        "B_L_Grover (OCR_PENDING)", "NCERT body (OCR_PENDING)",
        "Slide PDFs 10/11/15 (OCR_PENDING)", "mp_gk (BLOCKED_MISSING_CORPUS)"]
    return block


def coverage_counts(block):
    units = sum(len(b["units"]) for b in block["books"].values())
    sections = sum(len(u.get("sections", [])) for b in block["books"].values() for u in b["units"])
    return units, sections


def read_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write_json(path, obj):
    text = json.dumps(obj, ensure_ascii=False, indent=2) + "\n"
    for bad in ("\u2013", "\u2014"):
        if bad in text:
            raise SystemExit("refusing to write %s: found U+%04X" % (path, ord(bad)))
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def main():
    locators = read_json(LOCATORS)
    for chapter_id in ("MH-13", "MH-14", "MH-15", "MH-16"):
        key = chapter_id.lower().replace("mh-", "mh-")
        smap = read_json(DATA % key)
        valid = read_json(VALID % key)
        block = build_block(chapter_id, locators, smap)
        units, sections = coverage_counts(block)

        smap["step1_gap_closure"] = block
        if isinstance(smap.get("step1_full_sources"), dict):
            smap["step1_full_sources"]["status"] = "RESULT_READY_PRODUCER_SIDE"
            smap["step1_full_sources"]["gap_closure_pass"] = "LANE4-SQUAD-5-4-GAP-CLOSURE-01"
            smap["step1_full_sources"]["gap_closure_evidence"] = block["evidence_file"]
        smap["independent_acceptance"] = "PENDING"
        write_json(DATA % key, smap)

        valid["status"] = "RESULT_READY"
        valid["independent_acceptance"] = "PENDING"
        valid["step2_started"] = False
        valid["zero_dash"] = True
        valid["not_searched"] = [
            "B_L_Grover (OCR_PENDING)", "NCERT body (OCR_PENDING)",
            "Slide PDFs 10/11/15 (OCR_PENDING)", "mp_gk (BLOCKED_MISSING_CORPUS)"]
        valid["searched_books"] = ["Spectrum 2020", "Spectrum 2017", "Banerjee-Dube",
                                   "Tamil Nadu Class 12", "Udaan 2021",
                                   "Spectrum Revision Notes", "Spectrum Short Notes"]
        valid["sources_searched"] = ["spectrum_2020", "spectrum_2017", "banerjee_dube",
                                     "tn_class12", "udaan_2021", "revision_notes", "short_notes"]
        valid["limits"] = ("Locator-level only. A located heading or term is a position, not a fact. "
                           "A printed page is read off the sheet for every mapped sheet; a sheet with no "
                           "printed number is reported as null rather than guessed.")
        valid["legacy_term_pass"] = ("ab3c805f baseline keyword pass kept unchanged; its page lists were "
                                     "not reverified in this pass")
        valid["gap_closure"] = {
            "pass": "LANE4-SQUAD-5-4-GAP-CLOSURE-01",
            "opened_gaps_from_ab3c805f": ["Spectrum 2017", "Banerjee-Dube", "TN Class 12", "MP GK"],
            "closed_gaps": ["Spectrum 2017", "Banerjee-Dube", "TN Class 12", "Udaan 2021"],
            "still_open": ["B_L_Grover (OCR_PENDING)", "NCERT body (OCR_PENDING)",
                           "Slide PDFs 10/11/15 (OCR_PENDING)", "mp_gk (BLOCKED_MISSING_CORPUS)"],
            "units_mapped": units,
            "section_locators": sections,
            "evidence_file": block["evidence_file"],
            "extractor": block["extractor"],
        }
        valid["ocr_pending"] = [{"source": o["source"], "state": o["state"], "observed": o["observed"]}
                                for o in OCR_PENDING]
        valid["blocked_missing_corpus"] = [{"source": b["source"], "state": b["state"],
                                            "observed": b["observed"],
                                            "unserved_topics": b["unserved_topics"]} for b in BLOCKED]
        valid["checks_run"] = [
            "spectrum text-layer keyword locator",
            "chapter-scoped sheet and printed-page extraction (pypdf)",
            "chapter opener verified against BOOK-MAP Revision 2 sheet table",
            "printed page read off the sheet for each mapped sheet",
            "dash-free scan",
            "JSON parse",
        ]
        write_json(VALID % key, valid)
        print("%s ok: books=%d units=%d sections=%d" % (
            chapter_id, len(block["books"]), units, sections))
    return 0


if __name__ == "__main__":
    sys.exit(main())