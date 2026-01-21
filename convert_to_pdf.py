#!/usr/bin/env python3
"""Convert ABSTRACT.md to PDF"""

import markdown2
from pathlib import Path

# Read the markdown file
md_file = Path("ABSTRACT.md")
pdf_file = Path("ABSTRACT.pdf")

print(f"Reading {md_file}...")
markdown_text = md_file.read_text(encoding='utf-8')

# Convert markdown to HTML
print("Converting markdown to HTML...")
html = markdown2.markdown(markdown_text, extras=['tables', 'fenced-code-blocks'])

# Create styled HTML
html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>JARVIS-MED Abstract</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            max-width: 800px;
            margin: 40px auto;
            padding: 20px;
            color: #333;
        }}
        h1 {{
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }}
        h2 {{
            color: #34495e;
            margin-top: 30px;
            border-bottom: 2px solid #ecf0f1;
            padding-bottom: 5px;
        }}
        h3 {{
            color: #7f8c8d;
        }}
        strong {{
            color: #2980b9;
        }}
        code {{
            background-color: #f4f4f4;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Courier New', monospace;
        }}
        ul, ol {{
            margin: 15px 0;
        }}
        hr {{
            border: none;
            border-top: 2px solid #ecf0f1;
            margin: 30px 0;
        }}
    </style>
</head>
<body>
{html}
</body>
</html>
"""

# Write HTML file (temporary)
html_file = Path("ABSTRACT_temp.html")
html_file.write_text(html_content, encoding='utf-8')
print(f"Created temporary HTML file: {html_file}")

# Try to convert to PDF using wkhtmltopdf
try:
    import pdfkit
    print("Converting HTML to PDF using wkhtmltopdf...")
    pdfkit.from_file(str(html_file), str(pdf_file))
    print(f"✓ PDF created successfully: {pdf_file}")
    html_file.unlink()  # Clean up temporary file
except Exception as e:
    print(f"wkhtmltopdf not available: {e}")
    print("\nTrying alternative method using weasyprint...")
    
    try:
        # Install weasyprint if needed
        import subprocess
        subprocess.run(["pip", "install", "weasyprint"], check=True, capture_output=True)
        
        from weasyprint import HTML
        print("Converting HTML to PDF using weasyprint...")
        HTML(string=html_content).write_pdf(str(pdf_file))
        print(f"✓ PDF created successfully: {pdf_file}")
        html_file.unlink()  # Clean up temporary file
    except Exception as e2:
        print(f"Weasyprint also failed: {e2}")
        print(f"\nHTML file saved as: {html_file}")
        print("You can open this HTML file in a browser and print to PDF manually.")
        print("\nOr install wkhtmltopdf from: https://wkhtmltopdf.org/downloads.html")
