#!/usr/bin/env python3
"""
upgrade_narrative_svg_metadata.py
Replaces generic titles/descriptions in the 6 economy narrative SVGs with substantive text.
"""
import os
import re
import xml.etree.ElementTree as ET

DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "economy", "assets", "generated", "infographics", "narratives")

UPGRADES = {
    "INFOG-E03-P01-mahalanobis-vs-1991-lpg.svg": (
        "Structural Shift in Indian Planning: Mahalanobis Heavy Industrialization vs 1991 LPG Reforms",
        "Comparative visual matrix contrasting the state-led import-substitution industrialization model of the Second Five Year Plan with the post-1991 market-oriented Liberalisation, Privatisation, and Globalisation architecture."
    ),
    "INFOG-E04-P01-multidimensional-poverty-mpi.svg": (
        "NITI Aayog National Multidimensional Poverty Index: Three Dimensions and Twelve Indicators",
        "Decomposition of the Alkire-Foster MPI methodology illustrating the weighted deprivation indicators across Health, Education, and Standard of Living in India and Madhya Pradesh."
    ),
    "INFOG-E13-P01-msme-classification-udyam.svg": (
        "Revised Composite MSME Classification: Investment and Turnover Thresholds under Udyam",
        "Statutory criteria established under the MSMED Act 2006 revised in 2020 defining Micro, Small, and Medium Enterprises based on dual investment and annual turnover ceilings."
    ),
    "INFOG-E14-P01-pm-gati-shakti-logistics.svg": (
        "PM Gati Shakti National Master Plan: Integrated Multi-Modal Logistics Infrastructure",
        "Synchronised infrastructure planning framework connecting seven economic engines: roads, railways, airports, ports, mass transport, waterways, and logistics nodes."
    ),
    "INFOG-E21-P01-mp-tribal-economy-pesa.svg": (
        "Madhya Pradesh Tribal Economy: Forest Produce Rights and Gram Sabha Empowerment under PESA",
        "Institutional structure of customary tribal economic rights in 89 development blocks covering minor forest produce collection, Tendu leaf marketing, and local mineral governance."
    ),
    "INFOG-E23-P01-mp-public-finance-frbm.svg": (
        "Madhya Pradesh Public Finance: Fiscal Consolidation and Debt Trajectory under MP FRBM Act",
        "Analysis of Madhya Pradesh state finances illustrating revenue surplus trends, capital expenditure priorities, and fiscal deficit limits compliance."
    )
}

def main():
    for fname, (new_title, new_desc) in UPGRADES.items():
        fpath = os.path.join(DIR, fname)
        if not os.path.exists(fpath):
            print(f"Not found: {fname}")
            continue
        with open(fpath, "r", encoding="utf-8") as f:
            content = f.read()

        # Update title text
        content = re.sub(r'(<title\b[^>]*>).*?(</title>)', rf'\g<1>{new_title}\g<2>', content, count=1, flags=re.S)
        # Update desc text
        content = re.sub(r'(<desc\b[^>]*>).*?(</desc>)', rf'\g<1>{new_desc}\g<2>', content, count=1, flags=re.S)

        # Check dashes
        assert '\u2014' not in content and '\u2013' not in content, f"Dash found in {fname}"
        # Validate XML
        ET.fromstring(content)

        with open(fpath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Upgraded substantive metadata: {fname}")

if __name__ == "__main__":
    main()

