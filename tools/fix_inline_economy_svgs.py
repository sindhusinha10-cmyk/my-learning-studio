import os
import re
import xml.etree.ElementTree as ET

UPGRADES = {
    "E03": (
        "Structural Shift in Indian Planning: Mahalanobis Heavy Industrialization vs 1991 LPG Reforms",
        "Comparative visual matrix contrasting the state-led import-substitution industrialization model of the Second Five Year Plan with the post-1991 market-oriented Liberalisation, Privatisation, and Globalisation architecture."
    ),
    "E04": (
        "NITI Aayog National Multidimensional Poverty Index: Three Dimensions and Twelve Indicators",
        "Decomposition of the Alkire-Foster MPI methodology illustrating the weighted deprivation indicators across Health, Education, and Standard of Living in India and Madhya Pradesh."
    ),
    "E13": (
        "Revised Composite MSME Classification: Investment and Turnover Thresholds under Udyam",
        "Statutory criteria established under the MSMED Act 2006 revised in 2020 defining Micro, Small, and Medium Enterprises based on dual investment and annual turnover ceilings."
    ),
    "E14": (
        "PM Gati Shakti National Master Plan: Integrated Multi-Modal Logistics Infrastructure",
        "Synchronised infrastructure planning framework connecting seven economic engines: roads, railways, airports, ports, mass transport, waterways, and logistics nodes."
    ),
    "E21": (
        "Madhya Pradesh Tribal Economy: Forest Produce Rights and Gram Sabha Empowerment under PESA",
        "Institutional structure of customary tribal economic rights in 89 development blocks covering minor forest produce collection, Tendu leaf marketing, and local mineral governance."
    ),
    "E23": (
        "Madhya Pradesh Public Finance: Fiscal Consolidation and Debt Trajectory under MP FRBM Act",
        "Analysis of Madhya Pradesh state finances illustrating revenue surplus trends, capital expenditure priorities, and fiscal deficit limits compliance."
    )
}

TARGET_FILES = [
    "economy/book/src/03-growth-planning-structural-change.html",
    "economy/book/src/04-poverty-work-human-development.html",
    "economy/book/src/13-industrial-policy-disinvestment.html",
    "economy/book/src/14-infrastructure-logistics.html",
    "economy/book/src/21-mp-tribal-rural-economy.html",
    "economy/book/src/23-mp-state-finance-budget.html"
]

for fpath in TARGET_FILES:
    if not os.path.exists(fpath):
        continue
    with open(fpath, "r", encoding="utf-8") as fp:
        content = fp.read()

    # 1. Fix mismatched </td> in 21-mp-tribal-rural-economy.html
    if "Minor Forest Produce (MFP):</td>" in content:
        content = content.replace("Minor Forest Produce (MFP):</td>", "Minor Forest Produce (MFP):</tspan>")
        print(f"Fixed mismatched </td> tag in {fpath}")

    # 2. Upgrade titles and descs
    for code, (subst_title, subst_desc) in UPGRADES.items():
        # Title replacement
        pattern_t = rf'(<title id="[^"]*{code}[^"]*">)[^<]*(</title>)'
        content = re.sub(pattern_t, rf'\g<1>{subst_title}\g<2>', content, flags=re.I)

        # Desc replacement
        pattern_d = rf'(<desc id="[^"]*{code}[^"]*">)[^<]*(</desc>)'
        content = re.sub(pattern_d, rf'\g<1>{subst_desc}\g<2>', content, flags=re.I)

    # Check zero dashes
    assert '\u2014' not in content and '\u2013' not in content, f"Dash in {fpath}"

    with open(fpath, "w", encoding="utf-8") as fp:
        fp.write(content)
    print(f"Updated {fpath}")

print("All target files updated!")

