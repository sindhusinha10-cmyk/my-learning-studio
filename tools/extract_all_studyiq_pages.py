import fitz
import os
import re

folder = "economy/studyiq upsc economics crux"
files = sorted([f for f in os.listdir(folder) if f.endswith(".pdf")])

report_sections = []

# Mapping each PDF to our Economy Displays
MAPPING = {
    "Basics-of-Economy-4-Final_1694077216.pdf": ("Display 01 & Display 03", "Macro Foundations, Economic Systems & Market Equilibrium"),
    "National-Income-Final_1694077226.pdf": ("Display 01", "National Income Aggregates, GDP/GNP/NDP/NNP, GVA, Deflator"),
    "Money-Final_1694077237.pdf": ("Display 07", "Money Evolution, Aggregates (M0-M3), Money Multiplier, CBDC"),
    "Inflation-Final-Final_1694077267.pdf": ("Display 02 & Display 07", "Inflation Dynamics, CPI vs WPI, Phillips Curve, Stagflation"),
    "Monetary-Policy-Final-Final_1694077282.pdf": ("Display 07", "Monetary Policy Instruments, MPC Mandate, Transmission Channels"),
    "Copy-of-Banking-Final-Final_1694077251.pdf": ("Display 08", "Banking Architecture, NPAs, IBC, Basel III, PSL, Financial Inclusion"),
    "Financial-Market--FINAL-Final_1694077441.pdf": ("Display 08", "Money vs Capital Markets, T-Bills, Equity, Bonds, SEBI"),
    "Taxation-FINAL_1694077297.pdf": ("Display 05", "Direct & Indirect Taxes, GST Architecture, Tax Buoyancy, Reforms"),
    "Budget-and-Fiscal-Policy_1694077426.pdf": ("Display 05 & Display 06", "Union Budget Accounts, Deficit Typology, FRBM Act, Debt Dynamics"),
    "Growth-and-Development--FINAL-Final_1694077628.pdf": ("Display 03 & Display 04", "Growth vs Development, HDI, MPI, Green GDP, SDGs"),
    "Poverty-Inequality--Hunger-Final_1694077655.pdf": ("Display 04", "Poverty Lines (Alagh, Lakdawala, Tendulkar, Rangarajan), Gini, GHI"),
    "Inclusive-Growth-FINAL-Final_1704623568.pdf": ("Display 04 & Display 22", "Inclusive Growth Pillars, Digital Public Infrastructure, Social Capex"),
    "Population-and-Demographic-dividend-Final_1694077676.pdf": ("Display 04 & Display 21", "Demographic Transition, Working Age Window, TFR, Census Analysis"),
    "Class-24-Unemployment-and-Labour-Reforms-final-File_1694077689.pdf": ("Display 04 & Display 15", "Unemployment Types, PLFS Metrics, Gig Economy, 4 Labour Codes"),
    "Industrial-Policy-and-Manufacturing-FINAL-Final_1694077701.pdf": ("Display 13 & Display 14", "IPR 1948-1991, MSME Udyam, PLI Schemes, PM Gati Shakti, Disinvestment"),
    "External-Sector-Final---Copy_1694077452.pdf": ("Display 16", "Balance of Payments, CAD, Convertibility, Exchange Rates, WTO & FTAs")
}

for fname in files:
    doc = fitz.open(os.path.join(folder, fname))
    display_target, display_topic = MAPPING.get(fname, ("General", "Economics"))
    
    pdf_summary = []
    pdf_summary.append(f"## MODULE: {fname}")
    pdf_summary.append(f"- **Total Pages**: {len(doc)} pages")
    pdf_summary.append(f"- **Target Repository Display**: {display_target} ({display_topic})")
    pdf_summary.append("- **Exhaustive Page-by-Page Pedagogical Breakdown**:\n")
    
    for p_idx in range(len(doc)):
        p_num = p_idx + 1
        page = doc[p_idx]
        text = page.get_text()
        lines = [l.strip() for l in text.splitlines() if l.strip() and not l.startswith("For More Study Material") and not l.startswith("Page no.")]
        
        # Extract headings and bullet points
        page_headings = [l for l in lines[:6] if len(l) < 70 and not l.isdigit()]
        top_heading = page_headings[0] if page_headings else f"Page {p_num} Concepts"
        
        # Identify key terms
        concepts = []
        for line in lines:
            if ":" in line and len(line) < 100:
                concepts.append(line.split(":")[0].strip())
            elif line.startswith(("●", "•", "-", "1.", "2.", "3.", "4.", "5.")):
                c_clean = re.sub(r'^[●•\-\d\.]\s*', '', line).strip()
                if len(c_clean) < 50:
                    concepts.append(c_clean)
        
        uniq_concepts = []
        for c in concepts:
            if c and c not in uniq_concepts and len(c) > 3 and not c.isdigit():
                uniq_concepts.append(c)
                
        # Sample text summary
        sample_body = " ".join(lines[1:8]) if len(lines) > 1 else "Visual / Tabular diagram page."
        sample_body = sample_body[:250].replace("\u2014", "-").replace("\u2013", "-")
        
        pdf_summary.append(f"### Page {p_num}: {top_heading}")
        pdf_summary.append(f"- **Key Concepts & Entities**: {', '.join(uniq_concepts[:8]) if uniq_concepts else 'Primary introductory schema'}")
        pdf_summary.append(f"- **Core Sub-Topic Detail**: {sample_body}")
        
    report_sections.append("\n".join(pdf_summary))

full_report = "\n\n---\n\n".join(report_sections)
os.makedirs("scratch", exist_ok=True)
with open("scratch/studyiq_page_by_page_extracted.md", "w", encoding="utf-8") as fp:
    fp.write(full_report)

print("Page-by-page extraction completed! Total bytes:", len(full_report))

