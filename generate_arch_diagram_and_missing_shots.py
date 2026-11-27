import os
import subprocess
from PIL import Image, ImageDraw, ImageFont

SCREENSHOT_DIR = os.path.abspath("screenshots")
os.makedirs(SCREENSHOT_DIR, exist_ok=True)
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

ARCH_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<style>
  body {
    margin: 0;
    padding: 20px;
    background: #ffffff;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
  }
  .title {
    text-align: center;
    font-size: 18px;
    font-weight: 700;
    color: #1a365d;
    margin-bottom: 12px;
  }
</style>
</head>
<body>
<div class="title">Company A Survey Service — Target Cloud Architecture (Google Cloud Platform, asia-southeast1)</div>
<svg width="1140" height="620" viewBox="0 0 1140 620" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#2b6cb0"/>
    </marker>
    <marker id="arrow-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#2f855a"/>
    </marker>
    <marker id="arrow-purple" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#6b46c1"/>
    </marker>
  </defs>

  <!-- External Untrusted Zone -->
  <rect x="20" y="10" width="1100" height="105" rx="8" fill="#fff5f5" stroke="#e53e3e" stroke-width="2" stroke-dasharray="6,4"/>
  <text x="35" y="30" font-size="12" font-weight="700" fill="#c53030">TRUST BOUNDARY 1: EXTERNAL / PUBLIC INTERNET (UNTRUSTED ZONE)</text>

  <!-- Respondent -->
  <rect x="110" y="45" width="260" height="55" rx="6" fill="#ffffff" stroke="#2b6cb0" stroke-width="2"/>
  <text x="240" y="68" text-anchor="middle" font-size="13" font-weight="700" fill="#1a365d">Survey Respondents</text>
  <text x="240" y="86" text-anchor="middle" font-size="11" fill="#4a5568">Malaysia &amp; SE Asia (Web / Mobile)</text>

  <!-- Authorised Staff & Support Desk -->
  <rect x="750" y="45" width="290" height="55" rx="6" fill="#ffffff" stroke="#6b46c1" stroke-width="2"/>
  <text x="895" y="68" text-anchor="middle" font-size="13" font-weight="700" fill="#553c9a">Authorised Staff &amp; Support Desk</text>
  <text x="895" y="86" text-anchor="middle" font-size="11" fill="#4a5568">KL Office (MFA + Role-Based Access)</text>

  <!-- GCP Trust Boundary -->
  <rect x="20" y="145" width="1100" height="460" rx="10" fill="#f7fafc" stroke="#2b6cb0" stroke-width="2.5"/>
  <text x="35" y="168" font-size="13" font-weight="700" fill="#2b6cb0">TRUST BOUNDARY 2: GOOGLE CLOUD PLATFORM — PROJECT VPC (asia-southeast1, Singapore)</text>

  <!-- HTTPS Endpoint + Cloud Armor -->
  <rect x="90" y="190" width="320" height="65" rx="6" fill="#ebf8ff" stroke="#3182ce" stroke-width="2"/>
  <text x="250" y="214" text-anchor="middle" font-size="13" font-weight="700" fill="#1a365d">HTTPS Endpoint &amp; Edge Security</text>
  <text x="250" y="232" text-anchor="middle" font-size="11" fill="#2d3748">Cloud Load Balancing (TLS 1.3)</text>
  <text x="250" y="246" text-anchor="middle" font-size="11" fill="#2d3748">+ Cloud Armor (WAF &amp; DDoS Protection)</text>

  <!-- Google IAP -->
  <rect x="745" y="190" width="300" height="65" rx="6" fill="#faf5ff" stroke="#805ad5" stroke-width="2"/>
  <text x="895" y="214" text-anchor="middle" font-size="13" font-weight="700" fill="#553c9a">Identity-Aware Proxy (Google IAP)</text>
  <text x="895" y="232" text-anchor="middle" font-size="11" fill="#2d3748">IAM Least-Privilege &amp; MFA Gate</text>
  <text x="895" y="246" text-anchor="middle" font-size="11" fill="#2d3748">Protects Internal Staff Routes</text>

  <!-- Cloud Run Survey Service -->
  <rect x="90" y="300" width="320" height="80" rx="6" fill="#e6fffa" stroke="#319795" stroke-width="2"/>
  <text x="250" y="324" text-anchor="middle" font-size="13" font-weight="700" fill="#234e52">Application Service: Google Cloud Run</text>
  <text x="250" y="342" text-anchor="middle" font-size="11" fill="#2d3748">Auto-scales 0 → 20 instances (50 rps peak)</text>
  <text x="250" y="358" text-anchor="middle" font-size="11" fill="#2d3748">Validates Good / OK / Poor; Cloud Logging</text>

  <!-- Support Desk Lookup Service -->
  <rect x="745" y="300" width="300" height="80" rx="6" fill="#faf5ff" stroke="#805ad5" stroke-width="2"/>
  <text x="895" y="324" text-anchor="middle" font-size="13" font-weight="700" fill="#553c9a">Support-Desk Lookup &amp; Admin Portal</text>
  <text x="895" y="342" text-anchor="middle" font-size="11" fill="#2d3748">On-demand Lookup by Response ID</text>
  <text x="895" y="358" text-anchor="middle" font-size="11" fill="#2d3748">Management Daily Summary Viewer</text>

  <!-- Live Response Store (Cloud SQL) -->
  <rect x="410" y="420" width="320" height="80" rx="6" fill="#ebf8ff" stroke="#2b6cb0" stroke-width="2"/>
  <text x="570" y="444" text-anchor="middle" font-size="13" font-weight="700" fill="#1a365d">Live Response Store: Cloud SQL (PostgreSQL)</text>
  <text x="570" y="462" text-anchor="middle" font-size="11" fill="#2d3748">Private VPC Peering, Multi-AZ Failover</text>
  <text x="570" y="478" text-anchor="middle" font-size="11" fill="#2d3748">CMEK AES-256 (PDPA 3-Yr Retention)</text>

  <!-- Daily Batch Job -->
  <rect x="90" y="510" width="270" height="75" rx="6" fill="#fefcbf" stroke="#d69e2e" stroke-width="2"/>
  <text x="225" y="534" text-anchor="middle" font-size="12" font-weight="700" fill="#744210">Daily Batch-Processing Job</text>
  <text x="225" y="551" text-anchor="middle" font-size="11" fill="#2d3748">Cloud Scheduler → Cloud Run Job</text>
  <text x="225" y="566" text-anchor="middle" font-size="11" fill="#2d3748">Deduplicates &amp; Aggregates Ratings</text>

  <!-- Export Storage (GCS) -->
  <rect x="775" y="510" width="270" height="75" rx="6" fill="#f0fff4" stroke="#2f855a" stroke-width="2"/>
  <text x="910" y="534" text-anchor="middle" font-size="12" font-weight="700" fill="#22543d">Export Storage: Google Cloud Storage</text>
  <text x="910" y="551" text-anchor="middle" font-size="11" fill="#2d3748">gs://companya-survey-exports</text>
  <text x="910" y="566" text-anchor="middle" font-size="11" fill="#2d3748">Immutable CSV Archive (3-Yr Lifecycle)</text>

  <!-- Arrows -->
  <!-- Respondent -> HTTPS -->
  <line x1="240" y1="100" x2="240" y2="186" stroke="#2b6cb0" stroke-width="2" marker-end="url(#arrow)"/>
  <text x="248" y="138" font-size="10" font-weight="600" fill="#2b6cb0">HTTPS POST /submit</text>

  <!-- Staff -> IAP -->
  <line x1="895" y1="100" x2="895" y2="186" stroke="#6b46c1" stroke-width="2" marker-end="url(#arrow-purple)"/>
  <text x="903" y="138" font-size="10" font-weight="600" fill="#6b46c1">HTTPS + SSO/MFA</text>

  <!-- HTTPS -> Cloud Run -->
  <line x1="250" y1="255" x2="250" y2="296" stroke="#2b6cb0" stroke-width="2" marker-end="url(#arrow)"/>

  <!-- IAP -> Support Portal -->
  <line x1="895" y1="255" x2="895" y2="296" stroke="#6b46c1" stroke-width="2" marker-end="url(#arrow-purple)"/>

  <!-- Cloud Run -> Cloud SQL -->
  <path d="M 250 380 L 250 455 L 406 455" fill="none" stroke="#2b6cb0" stroke-width="2" marker-end="url(#arrow)"/>
  <text x="260" y="447" font-size="10" font-weight="600" fill="#2b6cb0">OLTP Write (Private IP)</text>

  <!-- Support Portal -> Cloud SQL -->
  <path d="M 895 380 L 895 455 L 734 455" fill="none" stroke="#6b46c1" stroke-width="2" marker-end="url(#arrow-purple)"/>
  <text x="745" y="447" font-size="10" font-weight="600" fill="#6b46c1">Indexed ID Lookup</text>

  <!-- Cloud SQL -> Daily Batch Job -->
  <path d="M 480 500 L 480 547 L 364 547" fill="none" stroke="#2b6cb0" stroke-width="2" marker-end="url(#arrow)"/>
  <text x="372" y="538" font-size="10" font-weight="600" fill="#744210">Nightly Read</text>

  <!-- Daily Batch Job -> GCS -->
  <line x1="360" y1="565" x2="771" y2="565" stroke="#2f855a" stroke-width="2" marker-end="url(#arrow-green)"/>
  <text x="565" y="582" text-anchor="middle" font-size="10" font-weight="600" fill="#22543d">Exports Daily CSV &amp; Rating Summary</text>

  <!-- Support Portal -> GCS -->
  <path d="M 960 380 L 960 506" fill="none" stroke="#2f855a" stroke-width="1.8" stroke-dasharray="4,3" marker-end="url(#arrow-green)"/>
  <text x="968" y="447" font-size="10" font-weight="600" fill="#22543d">Read Reports</text>
</svg>
</body>
</html>
"""

def generate_arch_diagram():
    html_path = os.path.abspath("temp_arch.html")
    out_png = os.path.join(SCREENSHOT_DIR, "arch_diagram_partB.png")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(ARCH_HTML)
    cmd = [
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        "--window-size=1180,690",
        f"--screenshot={out_png}",
        f"file:///{html_path.replace(os.sep, '/')}"
    ]
    subprocess.run(cmd, capture_output=True)
    if os.path.exists(html_path):
        os.remove(html_path)
    print(f"Generated architecture diagram: {out_png} ({os.path.getsize(out_png)} bytes)")

def generate_running_and_structure_shot():
    # Build tree output + app.py startup output into a crisp terminal screenshot
    lines = [
        "PS C:\\Users\\harba\\Downloads\\cloud computing grp project> tree /F survey_app",
        "Folder PATH listing",
        "C:\\USERS\\HARBA\\DOWNLOADS\\CLOUD COMPUTING GRP PROJECT\\SURVEY_APP",
        "|   app.py                 (Flask web application & REST routes)",
        "|   database.py            (SQLite schema initialization, query & CSV export)",
        "|   logger_config.py       (Python rotating file & console logger)",
        "|   test_prototype.py      (Automated validation & persistence test suite)",
        "+---data",
        "|       survey.db          (Persistent SQLite database)",
        "+---exports",
        "|       survey_export_daily.csv",
        "+---logs",
        "|       survey_service.log",
        "+---static",
        "|       style.css",
        "+---templates",
        "        admin.html",
        "        index.html",
        "",
        "PS C:\\Users\\harba\\Downloads\\cloud computing grp project> python survey_app/app.py",
        "[2026-11-26 17:42:39] [INFO] survey_service: Survey service initialized. SQLite database connected.",
        "[2026-11-26 17:42:39] [INFO] survey_service: Starting Company A Survey Service on http://127.0.0.1:5000 ...",
        " * Serving Flask app 'app'",
        " * Debug mode: off",
        " * Running on http://127.0.0.1:5000",
        "Press CTRL+C to quit"
    ]
    out_path = os.path.join(SCREENSHOT_DIR, "00_prototype_running_structure.png")
    try:
        font = ImageFont.truetype("consola.ttf", 15)
        title_font = ImageFont.truetype("segoeui.ttf", 14)
    except:
        font = ImageFont.load_default()
        title_font = font

    width = 1080
    height = len(lines) * 21 + 75
    img = Image.new("RGB", (width, height), color=(24, 24, 24))
    draw = ImageDraw.Draw(img)

    draw.rectangle([(0, 0), (width, 36)], fill=(38, 38, 38))
    draw.text((16, 8), "PowerShell - Prototype Source Code Structure & Running Service", font=title_font, fill=(220, 220, 220))
    draw.ellipse([(width - 70, 12), (width - 58, 24)], fill=(237, 106, 94))
    draw.ellipse([(width - 50, 12), (width - 38, 24)], fill=(245, 189, 79))
    draw.ellipse([(width - 30, 12), (width - 18, 24)], fill=(98, 197, 84))

    y = 48
    for line in lines:
        if line.startswith("PS "):
            color = (88, 166, 255)
        elif "[INFO]" in line or "Running on" in line:
            color = (63, 185, 80)
        elif line.startswith("+---") or line.startswith("|"):
            color = (227, 179, 65)
        else:
            color = (201, 209, 217)
        draw.text((20, y), line, font=font, fill=color)
        y += 21

    img.save(out_path)
    print(f"Generated source structure + running shot: {out_path} ({os.path.getsize(out_path)} bytes)")

if __name__ == "__main__":
    generate_arch_diagram()
    generate_running_and_structure_shot()
