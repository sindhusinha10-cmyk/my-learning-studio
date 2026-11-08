#!/usr/bin/env python3
"""Produce a non-authoritative page locator for the 28 History module topics.

Requires PyMuPDF. A match is neither evidence of source fidelity nor a reviewed
claim. PDF pages are one-based physical pages, not printed page numbers.
"""
from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[2]
SOURCES = [
    "history/resource/ancient/Tamil_Nadu_Board_Class_11_History_Ancient_Medieval.pdf",
    "history/resource/ancient/NCERT_Class_12_History_Part1_Ancient.pdf",
    "history/resource/medieval/NCERT_Class_12_History_Part2_Medieval.pdf",
    "history/resource/modern/Tamil_Nadu_Board_Class_12_History_Modern.pdf",
    "history/resource/modern/Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf",
]
TOPICS = {
    "H01": ["archaeology", "palaeolithic"],
    "H02": ["Harappan", "Mohenjodaro"],
    "H03": ["Rig Vedic", "samiti"],
    "H04": ["mahajanapadas", "Buddhism"],
    "H05": ["Mauryan", "Asoka"],
    "H06": ["Satavahanas", "Kushanas"],
    "H07": ["Vakatakas", "Gupta Empire"],
    "H08": ["Harshavardhana", "Hiuen Tsang"],
    "H09": ["Rashtrakutas", "Chola"],
    "H10": ["Tughlaq", "Khalji"],
    "H11": ["iqta", "Khusrau"],
    "H12": ["Kabir", "Sufism"],
    "H13": ["Vijayanagara", "Bahmani"],
    "H14": ["mansabdari", "Akbar"],
    "H15": ["Marathas", "Shivaji"],
    "H16": ["Plassey", "Buxar"],
    "H17": ["Subsidiary Alliance", "Doctrine of Lapse"],
    "H18": ["Permanent Settlement", "ryotwari"],
    "H19": ["Santhal", "Indigo"],
    "H20": ["1857", "Lakshmibai"],
    "H21": ["Brahmo Samaj", "Phule"],
    "H22": ["Indian National Congress", "Swadeshi"],
    "H23": ["Non-Cooperation", "Civil Disobedience"],
    "H24": ["Quit India", "Cabinet Mission"],
    "H25": ["Sanchi", "Ujjain"],
    "H26": ["Chandella", "Paramaras"],
    "H27": ["Holkar", "Durgavati"],
    "H28": ["Tatya Tope", "Jabalpur"],
}


def main() -> None:
    pages: dict[str, list[str]] = {}
    hashes: dict[str, str] = {}
    for source in SOURCES:
        path = ROOT / source
        hashes[source] = hashlib.sha256(path.read_bytes()).hexdigest()
        with pymupdf.open(path) as doc:
            pages[source] = [re.sub(r"\s+", " ", page.get_text()) for page in doc]

    out = ROOT / "history/work/HISTORY-SOURCE-CANDIDATE-INDEX-01.tsv"
    with out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["module", "search_term", "source_path", "source_sha256", "physical_pdf_page", "status"])
        for module, terms in TOPICS.items():
            for term in terms:
                found = 0
                pattern = re.compile(r"(?<!\w)" + re.escape(term) + r"(?!\w)", re.I)
                for source in SOURCES:
                    # The first seven physical pages often contain a table of contents.
                    for index, text in enumerate(pages[source][7:], start=8):
                        if pattern.search(text):
                            writer.writerow([module, term, source, hashes[source], index, "CANDIDATE_UNREVIEWED"])
                            found += 1
                            break
                if not found:
                    writer.writerow([module, term, "", "", "", "NO_TEXT_MATCH"])
    print(f"Wrote {out.relative_to(ROOT)}; all matches require human source review")


if __name__ == "__main__":
    main()
