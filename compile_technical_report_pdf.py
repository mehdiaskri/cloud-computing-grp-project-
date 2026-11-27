import os
import re
import subprocess
import markdown

def compile_pdf():
    md_path = os.path.abspath("GrpL_ASG_SWE309_TechnicalReport.md")
    html_path = os.path.abspath("temp_technical_report.html")
    pdf_path = os.path.abspath("GrpL_ASG_SWE309_TechnicalReport.pdf")

    with open(md_path, "r", encoding="utf-8") as f:
        md_text = f.read()

    # Clean LaTeX inline math for clean HTML rendering
    md_text = md_text.replace(
        r"$0.10 \times \text{Progress Report} + 0.50 \times \text{Technical Report} + 0.25 \times \text{Practical} + 0.15 \times \text{Report \& Presentation}$",
        "0.10 × Progress Report + 0.50 × Technical Report + 0.25 × Practical + 0.15 × Report & Presentation"
    )
    md_text = md_text.replace(r"$O(\log N)$", "O(log N)")
    md_text = md_text.replace(r"$12 - 2 = 10$", "12 − 2 = 10")
    md_text = md_text.replace(r"$\ge 30$", "≥ 30")

    # Convert relative image paths to absolute file:/// URLs for headless Chrome
    base_dir = os.path.abspath(".").replace("\\", "/")
    md_text = re.sub(r'\(screenshots/([^)]+)\)', rf'(file:///{base_dir}/screenshots/\1)', md_text)

    # Convert Markdown to HTML
    html_body = markdown.markdown(
        md_text,
        extensions=["tables", "fenced_code", "sane_lists"]
    )

    # Insert page breaks before major sections for clean report structure
    html_body = html_body.replace("<h2>APPENDIX 2:", '<div class="page-break"></div><h2>APPENDIX 2:')
    html_body = html_body.replace("<h2>PART A:", '<div class="page-break"></div><h2>PART A:')
    html_body = html_body.replace("<h2>APPENDIX 3:", '<div class="page-break"></div><h2>APPENDIX 3:')
    html_body = html_body.replace("<h2>APPENDIX 1:", '<div class="page-break"></div><h2>APPENDIX 1:')

    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>SWE309 Technical Report - Group L</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 18mm 16mm 18mm 16mm;
  }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
    font-size: 10pt;
    line-height: 1.5;
    color: #1a202c;
    max-width: 100%;
  }}
  h1 {{
    font-size: 18pt;
    color: #1a365d;
    border-bottom: 3px solid #2b6cb0;
    padding-bottom: 8px;
    margin-bottom: 16px;
  }}
  h2 {{
    font-size: 13.5pt;
    color: #1a365d;
    border-bottom: 2px solid #cbd5e0;
    padding-bottom: 4px;
    margin-top: 18px;
    margin-bottom: 10px;
  }}
  h3 {{
    font-size: 11.5pt;
    color: #2b6cb0;
    margin-top: 14px;
    margin-bottom: 6px;
  }}
  h4 {{
    font-size: 10.5pt;
    color: #2d3748;
    margin-top: 10px;
    margin-bottom: 4px;
  }}
  p {{
    margin-bottom: 8px;
    text-align: justify;
  }}
  ul, ol {{
    margin-left: 20px;
    margin-bottom: 8px;
  }}
  li {{
    margin-bottom: 4px;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 10px 0 14px 0;
    font-size: 8.5pt;
    page-break-inside: avoid;
  }}
  th, td {{
    border: 1px solid #cbd5e0;
    padding: 5px 7px;
    text-align: left;
    vertical-align: top;
  }}
  th {{
    background-color: #ebf8ff;
    color: #1a365d;
    font-weight: 700;
  }}
  tr:nth-child(even) {{
    background-color: #f7fafc;
  }}
  pre {{
    background: #f7fafc;
    border: 1px solid #e2e8f0;
    border-radius: 4px;
    padding: 8px 10px;
    font-family: "Courier New", Courier, monospace;
    font-size: 8pt;
    line-height: 1.3;
    overflow-x: auto;
    white-space: pre-wrap;
    page-break-inside: avoid;
  }}
  code {{
    font-family: "Courier New", Courier, monospace;
    font-size: 8.8pt;
    background: #edf2f7;
    padding: 1px 3px;
    border-radius: 3px;
  }}
  pre code {{
    background: none;
    padding: 0;
  }}
  img {{
    display: block;
    max-width: 96%;
    max-height: 410px;
    margin: 10px auto 4px auto;
    border: 1px solid #cbd5e0;
    border-radius: 4px;
  }}
  blockquote {{
    background: #fffbeb;
    border-left: 4px solid #d69e2e;
    padding: 8px 12px;
    margin: 10px 0;
    font-size: 9.2pt;
    color: #744210;
  }}
  .page-break {{
    page-break-before: always;
  }}
</style>
</head>
<body>
{html_body}
</body>
</html>
"""

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(full_html)

    chrome_cmd = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "--headless=new",
        "--disable-gpu",
        "--allow-file-access-from-files",
        f"--print-to-pdf={pdf_path}",
        html_path
    ]
    res = subprocess.run(chrome_cmd, capture_output=True, text=True)
    if os.path.exists(pdf_path):
        with open(pdf_path, "rb") as f:
            pdf_bytes = f.read()
        counts = re.findall(rb"/Count\s+(\d+)", pdf_bytes)
        print(f"SUCCESS: Generated {pdf_path} ({os.path.getsize(pdf_path)} bytes, Pages: {counts})")
        if os.path.exists(html_path):
            os.remove(html_path)
    else:
        print(f"ERROR: {res.stderr}")

if __name__ == "__main__":
    compile_pdf()
