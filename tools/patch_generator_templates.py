import re

UPGRADES = {
    "E03_P01_SVG": (
        'infog-e03-p01',
        "Structural Shift in Indian Planning: Mahalanobis Heavy Industrialization vs 1991 LPG Reforms",
        "Comparative visual matrix contrasting the state-led import-substitution industrialization model of the Second Five Year Plan with the post-1991 market-oriented Liberalisation, Privatisation, and Globalisation architecture."
    ),
    "E04_P01_SVG": (
        'infog-e04-p01',
        "NITI Aayog National Multidimensional Poverty Index: Three Dimensions and Twelve Indicators",
        "Decomposition of the Alkire-Foster MPI methodology illustrating the weighted deprivation indicators across Health, Education, and Standard of Living in India and Madhya Pradesh."
    ),
    "E13_P01_SVG": (
        'infog-e13-p01',
        "Revised Composite MSME Classification: Investment and Turnover Thresholds under Udyam",
        "Statutory criteria established under the MSMED Act 2006 revised in 2020 defining Micro, Small, and Medium Enterprises based on dual investment and annual turnover ceilings."
    ),
    "E14_P01_SVG": (
        'infog-e14-p01',
        "PM Gati Shakti National Master Plan: Integrated Multi-Modal Logistics Infrastructure",
        "Synchronised infrastructure planning framework connecting seven economic engines: roads, railways, airports, ports, mass transport, waterways, and logistics nodes."
    ),
    "E21_P01_SVG": (
        'infog-e21-p01',
        "Madhya Pradesh Tribal Economy: Forest Produce Rights and Gram Sabha Empowerment under PESA",
        "Institutional structure of customary tribal economic rights in 89 development blocks covering minor forest produce collection, Tendu leaf marketing, and local mineral governance."
    ),
    "E23_P01_SVG": (
        'infog-e23-p01',
        "Madhya Pradesh Public Finance: Fiscal Consolidation and Debt Trajectory under MP FRBM Act",
        "Analysis of Madhya Pradesh state finances illustrating revenue surplus trends, capital expenditure priorities, and fiscal deficit limits compliance."
    )
}

with open("economy/assets/source/generate_story_infographics.py", "r", encoding="utf-8") as f:
    text = f.read()

for var_name, (prefix, title, desc) in UPGRADES.items():
    # Find E03_P01_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675">
    old_target = f'{var_name} = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675">'
    new_replacement = f'{var_name} = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="{prefix}-title {prefix}-desc">\n  <title id="{prefix}-title">{title}</title>\n  <desc id="{prefix}-desc">{desc}</desc>'
    if old_target in text:
        text = text.replace(old_target, new_replacement)
        print(f"Patched {var_name}")
    else:
        print(f"Could not find exact target for {var_name}")

# Verify zero dashes
assert '\u2014' not in text and '\u2013' not in text, "Dash found!"

with open("economy/assets/source/generate_story_infographics.py", "w", encoding="utf-8") as f:
    f.write(text)

print("generate_story_infographics.py updated successfully!")

