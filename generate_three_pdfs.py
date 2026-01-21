#!/usr/bin/env python3
"""
Generate PDFs for three part-wise problem statements
"""

import os
from pathlib import Path
try:
    import markdown2
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.lib.enums import TA_LEFT, TA_CENTER
except ImportError:
    print("Installing required packages...")
    os.system("pip install markdown2 reportlab")
    import markdown2
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.lib.enums import TA_LEFT, TA_CENTER

def md_to_pdf(md_file, pdf_file):
    """Convert markdown file to PDF using ReportLab"""
    print(f"Converting {md_file} to {pdf_file}...")
    
    # Read markdown content
    with open(md_file, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # Create PDF
    doc = SimpleDocTemplate(pdf_file, pagesize=A4,
                           rightMargin=72, leftMargin=72,
                           topMargin=72, bottomMargin=18)
    
    # Container for the 'Flowable' objects
    elements = []
    
    # Define styles
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name='CustomH1',
                             parent=styles['Heading1'],
                             fontSize=24,
                             spaceAfter=12,
                             textColor='#2c3e50'))
    styles.add(ParagraphStyle(name='CustomH2',
                             parent=styles['Heading2'],
                             fontSize=18,
                             spaceAfter=10,
                             textColor='#34495e'))
    styles.add(ParagraphStyle(name='CustomH3',
                             parent=styles['Heading3'],
                             fontSize=14,
                             spaceAfter=8,
                             textColor='#7f8c8d'))
    styles.add(ParagraphStyle(name='CustomBody',
                             parent=styles['BodyText'],
                             fontSize=11,
                             spaceAfter=6))
    
    # Parse markdown and convert to PDF elements
    lines = md_content.split('\n')
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        
        if not line:
            elements.append(Spacer(1, 0.1*inch))
        elif line.startswith('# '):
            text = line[2:].strip()
            elements.append(Paragraph(text, styles['CustomH1']))
            elements.append(Spacer(1, 0.2*inch))
        elif line.startswith('## '):
            text = line[3:].strip()
            elements.append(Paragraph(text, styles['CustomH2']))
            elements.append(Spacer(1, 0.15*inch))
        elif line.startswith('### '):
            text = line[4:].strip()
            elements.append(Paragraph(text, styles['CustomH3']))
            elements.append(Spacer(1, 0.1*inch))
        elif line.startswith('#### '):
            text = line[5:].strip()
            elements.append(Paragraph(f"<b>{text}</b>", styles['CustomBody']))
        elif line.startswith('- ') or line.startswith('* '):
            text = line[2:].strip()
            elements.append(Paragraph(f"• {text}", styles['CustomBody']))
        elif line[0:1].isdigit() and '. ' in line:
            elements.append(Paragraph(line, styles['CustomBody']))
        elif line.startswith('```'):
            # Code block - collect until closing ```
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith('```'):
                code_lines.append(lines[i])
                i += 1
            code_text = '<br/>'.join(code_lines)
            elements.append(Paragraph(f'<font name="Courier" size=9>{code_text}</font>', 
                                    styles['CustomBody']))
        else:
            # Regular paragraph
            if line:
                elements.append(Paragraph(line, styles['CustomBody']))
        
        i += 1
    
    # Build PDF
    doc.build(elements)
    print(f"✓ Successfully created {pdf_file}")

def main():
    """Main function to generate all three PDFs"""
    
    # Define the three problem statements
    files_to_convert = [
        ("PART1_CLINICAL_DATA_INTEGRATION.md", "PART1_CLINICAL_DATA_INTEGRATION.pdf"),
        ("PART2_DRUG_DISCOVERY_AI.md", "PART2_DRUG_DISCOVERY_AI.pdf"),
        ("PART3_MEDICAL_AI_AUTOMATION.md", "PART3_MEDICAL_AI_AUTOMATION.pdf"),
    ]
    
    print("=" * 70)
    print("Generating PDFs for Three Part-Wise Problem Statements")
    print("=" * 70)
    print()
    
    success_count = 0
    failed_files = []
    
    for md_file, pdf_file in files_to_convert:
        try:
            if os.path.exists(md_file):
                md_to_pdf(md_file, pdf_file)
                success_count += 1
            else:
                print(f"✗ Error: {md_file} not found!")
                failed_files.append(md_file)
        except Exception as e:
            print(f"✗ Error converting {md_file}: {str(e)}")
            failed_files.append(md_file)
    
    print()
    print("=" * 70)
    print(f"PDF Generation Complete: {success_count}/{len(files_to_convert)} successful")
    print("=" * 70)
    
    if success_count == len(files_to_convert):
        print("\n✓ All PDFs generated successfully!")
        print("\nGenerated files:")
        for _, pdf_file in files_to_convert:
            print(f"  - {pdf_file}")
    elif failed_files:
        print(f"\n✗ Failed to generate PDFs for: {', '.join(failed_files)}")
    
    print("\nThree-Part Submission Structure:")
    print("  Part 1: Clinical Data Integration & Patient Digital Twin")
    print("  Part 2: AI-Driven Drug Discovery & Repurposing")
    print("  Part 3: Medical AI Automation & Clinical Decision Support")

if __name__ == "__main__":
    main()
