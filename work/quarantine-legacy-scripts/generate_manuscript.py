# QUARANTINED SCRIPT - DO NOT EXECUTE
# This script has been retired and permanently blocked from execution
# or writing to any canonical book files.
raise RuntimeError("QUARANTINED: Execution blocked. This script is retired.")

# generate_manuscript.py
import re

def clean_dashes(text):
    text = text.replace('\u2014', ' - ')
    text = text.replace('\u2013', '-')
    return text

# Template parts
html_header = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chapter 16: Advent of Europeans and British Territorial Expansion (1498-1849)</title>
<style>
  body {
    font-family: system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif;
    max-width: 960px;
    margin: 0 auto;
    padding: 36px 24px 100px;
    line-height: 1.68;
    color: #1c2733;
    background: #ffffff;
  }
  .container { width: 100%; margin: 0 auto; }
  
  /* Typography */
  h1 { font-family: Georgia, serif; font-size: 2.3rem; color: #183a56; line-height: 1.25; margin: 0 0 8px; }
  h2 { font-family: Georgia, serif; font-size: 1.6rem; color: #183a56; margin: 2.2rem 0 1rem; border-bottom: 2px solid #d7e0e8; padding-bottom: 8px; break-after: avoid; }
  h3 { font-family: Arial, sans-serif; font-size: 1.25rem; color: #1b6ca8; margin: 1.6rem 0 0.75rem; break-after: avoid; }
  h4 { font-family: Arial, sans-serif; font-size: 1.1rem; color: #183a56; margin: 1.3rem 0 0.5rem; break-after: avoid; }
  h5 { font-family: Arial, sans-serif; font-size: 0.95rem; color: #5b6b7c; text-transform: uppercase; letter-spacing: 0.05em; margin: 1rem 0 0.5rem; }
  p { margin: 0 0 1.1rem; text-align: justify; }
  ul, ol { margin: 0 0 1.25rem; padding-left: 1.6rem; }
  li { margin-bottom: 0.4rem; }
  strong { color: #0f172a; }
  
  /* Header Kicker & Dek */
  .kicker { font-family: Arial, sans-serif; font-size: 0.85rem; font-weight: bold; text-transform: uppercase; letter-spacing: 0.1em; color: #705821; margin-bottom: 6px; }
  .dek { font-family: Georgia, serif; font-size: 1.15rem; font-style: italic; color: #475569; margin-bottom: 1.5rem; line-height: 1.5; }
  .settles { background: #f8fafc; border-left: 4px solid #1b6ca8; padding: 12px 16px; margin: 1.5rem 0; border-radius: 0 6px 6px 0; font-size: 0.95rem; }
  
  /* Station Container */
  .station-block { margin-top: 3.5rem; padding-top: 2rem; border-top: 3px solid #183a56; break-before: page; }
  .station-tag { font-family: Arial, sans-serif; font-size: 0.8rem; font-weight: bold; color: #1b6ca8; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 4px; }
  
  /* 4-Phase Scaffolding */
  .phase { margin: 14px 0; padding: 12px 16px; border-radius: 6px; }
  .phase-trigger { background: #fff5f5; border-left: 4px solid #dc2626; }
  .phase-mech { background: #f0f7ff; border-left: 4px solid #1b6ca8; }
  .phase-outcome { background: #f0fdf4; border-left: 4px solid #16a34a; }
  .phase-trap { background: #fefce8; border-left: 4px solid #ca8a04; }
  .phase-lbl { font-family: Arial, sans-serif; font-size: 0.78rem; font-weight: bold; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 4px; }
  .lbl-trigger { color: #b91c1c; }
  .lbl-mech { color: #0369a1; }
  .lbl-outcome { color: #15803d; }
  .lbl-trap { color: #a16207; }
  
  /* Tables */
  .tablewrap { width: 100%; overflow-x: auto; margin: 1.5rem 0; }
  table.tbl { width: 100%; border-collapse: collapse; font-size: 0.88rem; margin: 8px 0; background: #ffffff; }
  table.tbl th, table.tbl td { border: 1px solid #cbd5e1; padding: 9px 12px; text-align: left; vertical-align: top; }
  table.tbl th { background: #183a56; color: #ffffff; font-family: Arial, sans-serif; font-size: 0.82rem; font-weight: bold; }
  table.tbl tr:nth-child(even) { background: #f8fafc; }
  caption { font-family: Arial, sans-serif; font-size: 0.82rem; font-style: italic; color: #64748b; margin-bottom: 6px; text-align: left; }
  
  /* Figures and SVGs */
  figure.svg-wrap { margin: 2rem 0; border: 1px solid #d7e0e8; border-radius: 8px; background: #ffffff; padding: 12px; break-inside: avoid; }
  figure.svg-wrap figcaption { font-family: Arial, sans-serif; font-size: 0.84rem; color: #475569; margin-top: 8px; padding-top: 8px; border-top: 1px solid #e2e8f0; line-height: 1.45; }
  figure.card-16-9 { margin: 2rem 0; border: 1px solid #d7e0e8; border-radius: 8px; background: #f8fafc; overflow: hidden; break-inside: avoid; }
  figure.card-16-9 .img-slot { width: 100%; aspect-ratio: 16 / 9; background: #e2e8f0; display: flex; flex-direction: column; align-items: center; justify-content: center; color: #64748b; font-family: Arial, sans-serif; text-align: center; padding: 20px; box-sizing: border-box; }
  figure.card-16-9 .img-slot .slot-title { font-weight: bold; color: #1e293b; font-size: 1.05rem; margin-bottom: 4px; }
  figure.card-16-9 .img-slot .slot-meta { font-size: 0.82rem; color: #64748b; }
  figure.card-16-9 figcaption { font-family: Arial, sans-serif; font-size: 0.84rem; color: #334155; padding: 10px 14px; background: #ffffff; border-top: 1px solid #e2e8f0; line-height: 1.45; }
  .sr-only { position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; overflow: hidden; clip: rect(0, 0, 0, 0); white-space: nowrap; border: 0; }
  svg, img { display: block; width: 100%; height: auto; }
  
  /* BY HAND Answer Engine */
  .byhand { background: #fbfcfe; border: 1.5px solid #cbd5e1; border-radius: 8px; padding: 18px 20px; margin: 2rem 0; break-inside: avoid; }
  .byhand-hdr { font-family: Arial, sans-serif; font-size: 0.82rem; font-weight: bold; text-transform: uppercase; letter-spacing: 0.08em; color: #1b6ca8; margin-bottom: 6px; }
  .byhand h4 { color: #183a56; margin-top: 0; margin-bottom: 12px; }
  .sketch-box { background: #f1f5f9; border: 1px dashed #94a3b8; border-radius: 6px; padding: 12px; margin: 12px 0; font-family: "Courier New", Courier, monospace; font-size: 0.82rem; line-height: 1.35; color: #0f172a; overflow-x: auto; white-space: pre; }
  .sketch-lbl { font-family: Arial, sans-serif; font-size: 0.78rem; font-weight: bold; text-transform: uppercase; color: #475569; margin-bottom: 4px; display: block; }
  .rubric-box { background: #fffbeb; border: 1px solid #fde68a; border-radius: 6px; padding: 10px 14px; margin: 12px 0; font-size: 0.84rem; color: #92400e; }
  .rubric-title { font-weight: bold; margin-bottom: 4px; }
  .model-ans { margin-top: 10px; font-size: 0.9rem; }
  
  /* Revision Note Card */
  .notecard { background: #f0fdf4; border: 1.5px solid #86efac; border-radius: 8px; padding: 14px 18px; margin: 1.5rem 0; break-inside: avoid; }
  .notecard-title { font-family: Arial, sans-serif; font-size: 0.82rem; font-weight: bold; text-transform: uppercase; letter-spacing: 0.08em; color: #166534; margin-bottom: 8px; }
  .notecard ul { margin: 0; padding-left: 1.25rem; font-size: 0.88rem; color: #14532d; }
  .notecard li { margin-bottom: 0.3rem; }

  /* Print Stylesheet */
  @media print {
    @page { size: A4 portrait; margin: 1.5cm; }
    body { font-size: 10.5pt; line-height: 1.45; color: #000; padding: 0; }
    .station-block { break-before: page; margin-top: 1.5rem; padding-top: 1rem; border-top: 2px solid #000; }
    h1, h2, h3, h4 { break-after: avoid; color: #000; }
    figure, .byhand, .notecard, table.tbl, .phase { break-inside: avoid; }
    table.tbl th { background: #333 !important; color: #fff !important; }
    .no-print { display: none !important; }
  }
</style>
</head>
<body>
<div class="container">
<header>
<p class="kicker">Volume 3 : Modern India : Chapter 16</p>
<h1>Advent of Europeans and British Territorial Expansion (1498-1849)</h1>
<p class="dek">From Spice Factories and Choke Points to Subcontinental Hegemony: The Geopolitical Mechanisms of Corporate Empire</p>
<div class="settles">
  <strong>What this chapter settles:</strong> How the Portuguese bypassed Ottoman middlemen using maritime choke points; how the Dutch and English converted commercial warehouses into fortified presidencies; how Anglo-French rivalry in the Carnatic invented kingmaker imperialism; how the Diwani of Bengal created a self-financing conquest machine; how modernized armies of Mysore and the Marathas were dismantled through coalition diplomacy and the Subsidiary Alliance; and how the British frontier closed at the Indus and Punjab in 1849.
</div>

<!-- 6-LINE CAUSAL SPINE TABLE -->
<section class="chain" data-causal="6">
<h3>The Causal Spine of European Expansion (In Six Lines)</h3>
<div class="tablewrap">
<table class="tbl chain">
<caption>Table 16.0: The Institutional and Geopolitical Causal Spine of Topic H16</caption>
<thead><tr><th style="width: 20%;">The Causal Axis</th><th>Historical and Institutional Mechanism (1498-1849)</th></tr></thead>
<tbody>
<tr><td><strong>Demand</strong></td><td>Direct oceanic access to Indian spices and textiles without paying Ottoman transit taxes, Mediterranean markups to Venice, or bullion drainage from London.</td></tr>
<tr><td><strong>Actor</strong></td><td>European chartered maritime corporations (Portuguese Estado da India, Dutch VOC, French Compagnie des Indes, and the English East India Company) interacting with fracturing regional successor states of the Mughal Empire.</td></tr>
<tr><td><strong>Forum</strong></td><td>Bilateral royal farmans, coastal factory leases, dynastic succession durbars, and subcontinental military battlefields.</td></tr>
<tr><td><strong>Instrument</strong></td><td>The Cartaz naval pass, fortified factory ramparts, European infantry drill, the Diwani fiscal pipe (1765), and Wellesley's Subsidiary Alliance system (1798).</td></tr>
<tr><td><strong>Outcome</strong></td><td>Complete military and territorial paramountcy: the elimination of European rivals (Diu 1509, Bedara 1759, Wandiwash 1760) and the sequential subjugation of Indian powers (Bengal 1765, Mysore 1799, Marathas 1818, Sindh 1843, and Punjab 1849).</td></tr>
<tr><td><strong>Gap</strong></td><td>Corporate profit extraction without administrative accountability. The divorce of power from responsibility led directly to agrarian famine, corporate insolvency, and British Parliamentary statutory intervention (Regulating Act 1773).</td></tr>
</tbody>
</table>
</div>
</section>
</header>
"""

print("Header loaded.")
