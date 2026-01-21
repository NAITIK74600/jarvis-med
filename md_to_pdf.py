#!/usr/bin/env python3
"""Convert ABSTRACT.md to PDF using reportlab"""

from pathlib import Path
import subprocess
import sys

# Install reportlab if needed
try:
    import reportlab
except ImportError:
    print("Installing reportlab...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "reportlab"])
    import reportlab

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_LEFT, TA_CENTER

# Read markdown
md_file = Path("ABSTRACT.md")
print(f"Reading {md_file}...")
content = md_file.read_text(encoding='utf-8')

# Create PDF
pdf_file = "ABSTRACT.pdf"
doc = SimpleDocTemplate(pdf_file, pagesize=letter,
                       rightMargin=72, leftMargin=72,
                       topMargin=72, bottomMargin=18)

# Container for the 'Flowable' objects
elements = []

# Define styles
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='CustomTitle', fontSize=18, textColor='#2c3e50', 
                         spaceAfter=12, bold=True))
styles.add(ParagraphStyle(name='CustomHeading', fontSize=14, textColor='#34495e',
                         spaceAfter=10, spaceBefore=10, bold=True))
styles.add(ParagraphStyle(name='CustomBody', fontSize=11, textColor='#333333',
                         spaceAfter=6, leading=14))

# Parse markdown and convert to PDF elements
lines = content.split('\n')
i = 0
while i < len(lines):
    line = lines[i].strip()
    
    if line.startswith('# '):
        # Main title
        text = line[2:].replace('🏥', '').strip()
        elements.append(Paragraph(text, styles['CustomTitle']))
        elements.append(Spacer(1, 12))
    
    elif line.startswith('## '):
        # Section heading
        text = line[3:].strip()
        elements.append(Spacer(1, 6))
        elements.append(Paragraph(text, styles['CustomHeading']))
    
    elif line.startswith('### '):
        # Subsection
        text = line[4:].strip()
        elements.append(Paragraph(f"<b>{text}</b>", styles['CustomBody']))
    
    elif line.startswith('**') and line.endswith('**'):
        # Bold paragraph
        text = line.strip('*')
        elements.append(Paragraph(f"<b>{text}</b>", styles['CustomBody']))
    
    elif line.startswith('- ') or line.startswith('* '):
        # Bullet point
        text = line[2:]
        elements.append(Paragraph(f"• {text}", styles['CustomBody']))
    
    elif line.startswith('1. ') or line.startswith('2. ') or line.startswith('3. ') or line.startswith('4. ') or line.startswith('5. '):
        # Numbered list
        text = line[3:]
        elements.append(Paragraph(f"{line[:3]}{text}", styles['CustomBody']))
    
    elif line == '---':
        # Horizontal rule
        elements.append(Spacer(1, 12))
    
    elif line and not line.startswith('#'):
        # Regular text - properly handle bold markdown
        import re
        text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', line)
        elements.append(Paragraph(text, styles['CustomBody']))
    
    elif not line:
        # Empty line
        elements.append(Spacer(1, 6))
    
    i += 1

# Build PDF
print(f"Generating PDF: {pdf_file}...")
doc.build(elements)
print(f"✓ PDF created successfully: {pdf_file}")
print(f"File saved at: {Path(pdf_file).absolute()}")
