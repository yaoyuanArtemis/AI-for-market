#!/usr/bin/env python3
"""
Executive Summary - Compact One-Page Version
"""

from docx import Document
from docx.shared import Pt, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

print("Creating compact executive summary (one page)...")

# Create document
doc = Document()

# Set smaller margins
sections = doc.sections
for section in sections:
    section.top_margin = Cm(1.5)
    section.bottom_margin = Cm(1.5)
    section.left_margin = Cm(2)
    section.right_margin = Cm(2)

# Title
title = doc.add_heading('EXECUTIVE SUMMARY', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
for run in title.runs:
    run.font.size = Pt(16)

subtitle = doc.add_paragraph('Global Market Risk-Return Analysis (2019-2025)')
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
subtitle_format = subtitle.runs[0]
subtitle_format.font.size = Pt(11)
subtitle_format.bold = True

# Core content
doc.add_heading('Key Findings', level=2)
for run in doc.paragraphs[-1].runs:
    run.font.size = Pt(11)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(6)
run = p.add_run('Gold')
run.bold = True
p.add_run(' delivers optimal risk-adjusted returns (')
run = p.add_run('Sharpe ratio: 0.936')
run.bold = True
p.add_run(', 12.7% annual return, 13.6% volatility), significantly outperforming all other assets. ')
run = p.add_run('US NASDAQ-100')
run.bold = True
p.add_run(' ranks second (0.716 Sharpe) with 14.6% return. Gold\'s ')
run = p.add_run('low correlation (r<0.1)')
run.bold = True
p.add_run(' with equities provides exceptional diversification. Market volatility declined 25-39% in 2024-25 versus 2019-23, signaling improved conditions.')

# Recommendation
doc.add_heading('Portfolio Recommendation', level=2)
for run in doc.paragraphs[-1].runs:
    run.font.size = Pt(11)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(6)
run = p.add_run('40% Gold + 35% US Tech (NASDAQ) + 25% Diversified Equities')
run.bold = True
p.add_run('. Expected Sharpe: ~0.75 vs. market 0.35. Achieves 20-25% risk reduction while maintaining strong returns through low-correlation asset allocation.')

# Add key chart (only one, smaller size)
doc.add_heading('Risk-Return Analysis', level=2)
for run in doc.paragraphs[-1].runs:
    run.font.size = Pt(11)

try:
    doc.add_picture('fig6_dashboard.png', width=Inches(6.2))
    last_paragraph = doc.paragraphs[-1]
    last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    last_paragraph.paragraph_format.space_before = Pt(3)
    last_paragraph.paragraph_format.space_after = Pt(3)
except Exception as e:
    print(f"Image insertion failed: {e}")

# Brief methodology
p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(3)
run = p.add_run('Methodology: ')
run.bold = True
run.font.size = Pt(9)
run = p.add_run('Analysis of 17 markets (2019-2025, 2,557 daily observations). Metrics: Sharpe ratio, VaR, CVaR, correlation, volatility.')
run.font.size = Pt(9)

# Save
doc.save('Executive_Summary_OnePage.docx')
print("Executive summary saved: Executive_Summary_OnePage.docx")

# Create text version and count words
summary_text = """Gold delivers optimal risk-adjusted returns (Sharpe ratio: 0.936, 12.7% annual return, 13.6% volatility), significantly outperforming all other assets. US NASDAQ-100 ranks second (0.716 Sharpe) with 14.6% return. Gold's low correlation (r<0.1) with equities provides exceptional diversification. Market volatility declined 25-39% in 2024-25 versus 2019-23, signaling improved conditions.

Portfolio Recommendation: 40% Gold + 35% US Tech (NASDAQ) + 25% Diversified Equities. Expected Sharpe: ~0.75 vs. market 0.35. Achieves 20-25% risk reduction while maintaining strong returns through low-correlation asset allocation."""

with open('Executive_Summary_OnePage.txt', 'w', encoding='utf-8') as f:
    f.write("EXECUTIVE SUMMARY\n")
    f.write("Global Market Risk-Return Analysis (2019-2025)\n\n")
    f.write(summary_text)

word_count = len(summary_text.split())
print(f"Text version saved: Executive_Summary_OnePage.txt")
print(f"\nCore content word count: {word_count} words")
print(f"Number of charts: 1 (comprehensive dashboard)")
print(f"Total pages: ~1 page")

print("\n" + "="*80)
print("Compact executive summary completed! Text + chart in one page")
print("="*80)
