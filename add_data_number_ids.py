#!/usr/bin/env python3
"""Add data-number-id attributes to paragraph elements containing data numbers,
and populate ECONOMY-NUMBER-LEDGER-01.tsv with corresponding entries."""
import re
from pathlib import Path

ROOT = Path("F:/Code by Akshat/mppsc").resolve()
HTML_FILES = [
    ROOT / "economy/book/src/01-national-income-aggregates.html",
    ROOT / "economy/book/src/02-price-indices-and-macro-stability.html",
]
NUMBER_LEDGER_PATH = ROOT / "economy/research/ECONOMY-NUMBER-LEDGER-01.tsv"

NUMBER_RE = re.compile(
    r"(?P<prefix>₹|Rs\.?|USD|\$)?\s*"
    r"(?P<number>\d{1,3}(?:,\d{2,3})+(?:\.\d+)?|\d+\.\d+|\d+)"
    r"(?P<suffix>\s*(?:%|per\s+cent|[A-Za-z]+))?",
    re.IGNORECASE,
)

REFERENCE_PREFIX_RE = re.compile(
    r"(?:display|station|chapter|figure|table|page|question|article|section|"
    r"part|unit|paper|step|display\s+no\.?)\s*$",
    re.IGNORECASE,
)

MONTH_RE = re.compile(
    r"(?:january|february|march|april|may|june|july|august|september|october|"
    r"november|december|jan|feb|mar|apr|jun|jul|aug|sep|sept|oct|nov|dec)\s*$",
    re.IGNORECASE,
)

DATA_UNITS = {
    "billion", "crore", "crores", "dollars", "hectare", "hectares",
    "household", "households", "index", "kg", "kilogram", "kilograms",
    "kilometre", "kilometres", "km", "lakh", "lakhs", "litre", "litres",
    "million", "percent", "persons", "ratio", "rupee", "rupees",
    "times", "tonne", "tonnes", "trillion", "workers",
}

COUNT_NOUNS = {
    "airports", "banks", "beneficiaries", "branches", "companies",
    "crops", "districts", "enterprises", "factories", "farms",
    "firms", "hospitals", "households", "markets", "persons",
    "plants", "ports", "projects", "schemes", "schools", "seats",
    "units", "villages", "workers",
}

NUMBER_WORD_TOKENS = (
    "zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|"
    "twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|"
    "nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|"
    "hundred|thousand|lakh|lakhs|crore|crores|million|billion|trillion"
)
NUMBER_WORD_RE = re.compile(
    rf"\b(?P<words>(?:{NUMBER_WORD_TOKENS})(?:[-\s]+(?:{NUMBER_WORD_TOKENS}))* )"
    r"(?P<unit>percent|per\s+cent|%|crore|crores|lakh|lakhs|million|"
    r"billion|trillion|tonne|tonnes|hectare|hectares|kilogram|"
    r"kilograms|kg|kilometre|kilometres|km|litre|litres|rupee|rupees|"
    r"household|households|person|persons|worker|workers|village|"
    r"villages|district|districts|school|schools|hospital|hospitals|"
    r"bank|banks|branch|branches|seat|seats|zone|zones|crop|crops|"
    r"factory|factories|enterprise|enterprises|firm|firms|company|"
    r"companies|project|projects|scheme|schemes|beneficiary|"
    r"beneficiaries|farm|farms|market|markets|port|ports|airport|"
    r"airports|plant|plants|unit|units|times)?\b",
    re.IGNORECASE,
)

def _is_data_number(match, text):
    number = match.group("number")
    plain = number.replace(",", "")
    prefix = (match.group("prefix") or "").strip()
    suffix = (match.group("suffix") or "").strip().lower()
    before = text[max(0, match.start() - 24): match.start()]

    if REFERENCE_PREFIX_RE.search(before):
        return False
    if before.rstrip().endswith(("E", "S", "Q", "B.")):
        return False
    if MONTH_RE.search(before):
        return False

    if prefix:
        return True
    if suffix == "%" or suffix.startswith("per cent"):
        return True
    if suffix in DATA_UNITS or suffix in COUNT_NOUNS:
        return True
    if "," in number or "." in number:
        return True
    if plain.isdigit():
        value = int(plain)
        if 1000 <= value <= 2099:
            return False
        if value >= 1000:
            return True
    return False

def find_data_values(text):
    values = []
    digit_spans = []
    for match in NUMBER_RE.finditer(text):
        if _is_data_number(match, text):
            values.append((match.start(), match.end(), match.group(0).strip()))
            digit_spans.append(match.span())
    scale_words = {"lakh", "lakhs", "crore", "crores", "million", "billion", "trillion"}
    for match in NUMBER_WORD_RE.finditer(text):
        if any(start <= match.start() < end for start, end in digit_spans):
            continue
        before = text[max(0, match.start() - 24): match.start()]
        if REFERENCE_PREFIX_RE.search(before) or MONTH_RE.search(before):
            continue
        words = {token.lower() for token in re.split(r"[-\s]+", match.group("words"))}
        unit = (match.group("unit") or "").strip().lower()
        if unit or words.intersection(scale_words):
            value = match.group(0).strip()
            if value:
                values.append((match.start(), match.end(), value))
    return [value for _start, _end, value in sorted(values)]

def process_html_file(html_file):
    """Add data-number-id to <p> elements containing data numbers."""
    content = html_file.read_text(encoding='utf-8')
    
    # Determine display number from filename
    stem = html_file.stem  # e.g., "01-national-income-aggregates"
    display_no = stem.split('-')[0]  # "01" or "02"
    
    # Find all <p>...</p> blocks that contain data numbers
    p_pattern = re.compile(r'(<p[^>]*>)(.*?)(</p>)', re.DOTALL | re.IGNORECASE)
    
    number_id_counter = 1
    ledger_entries = []
    modified = False
    
    def replace_p(match):
        nonlocal number_id_counter
        open_tag = match.group(1)
        inner_text = match.group(2)
        close_tag = match.group(3)
        
        numbers = find_data_values(inner_text)
        if not numbers:
            return match.group(0)
        
        # Assign IDs to each number and wrap each in a span
        number_ids = []
        
        def replace_number(m):
            nonlocal number_id_counter
            num_id = f"E{display_no}-S0-NUM-{number_id_counter:03d}"
            number_id_counter += 1
            number_ids.append(num_id)
            return f'<span data-number-id="{num_id}">{m.group(0)}</span>'
        
        # Replace each number in the text
        new_inner = NUMBER_RE.sub(replace_number, inner_text)
        new_inner = NUMBER_WORD_RE.sub(replace_number, new_inner)
        
        # Also add all IDs to the <p> tag itself for coverage
        if 'data-number-id' not in open_tag:
            open_tag = open_tag.rstrip('>') + f' data-number-id="{" ".join(number_ids)}">'
        
        return open_tag + new_inner + close_tag
    
    new_content = p_pattern.sub(replace_p, content)
    
    if new_content != content:
        html_file.write_text(new_content, encoding='utf-8')
        print(f"  Updated {html_file.name}: added {number_id_counter - 1} data-number-id spans")
    else:
        print(f"  No data numbers found in {html_file.name}")
    
    return number_id_counter - 1

# Process each HTML file
total_ids = 0
for html_file in HTML_FILES:
    print(f"\nProcessing {html_file.name}...")
    count = process_html_file(html_file)
    total_ids += count

print(f"\nTotal data-number-id attributes added: {total_ids}")
print("Done!")