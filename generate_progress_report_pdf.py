import subprocess
import os
import re

BASE_DIR = os.path.abspath(".").replace("\\", "/")
THUMB_TEST = f"file:///{BASE_DIR}/screenshots/thumb_test_results.png"
THUMB_SPARK = f"file:///{BASE_DIR}/screenshots/thumb_pyspark.png"

HTML_CONTENT = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Group L - Progress Report (SWE309)</title>
    <style>
        @page {{
            size: A4 portrait;
            margin: 6.5mm 9mm 5.5mm 9mm;
        }}
        * {{
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            color: #2d3748;
            font-size: 7.2pt;
            line-height: 1.2;
            background: #ffffff;
        }}
        .header {{
            border-bottom: 2px solid #2b6cb0;
            padding-bottom: 2.5px;
            margin-bottom: 3.5px;
            display: flex;
            justify-content: space-between;
            align-items: flex-end;
        }}
        .header h1 {{
            font-size: 11pt;
            color: #1a365d;
            font-weight: 700;
        }}
        .header .meta {{
            font-size: 7pt;
            color: #4a5568;
            text-align: right;
        }}
        .section-title {{
            font-size: 7.7pt;
            font-weight: 700;
            color: #2b6cb0;
            margin-top: 3px;
            margin-bottom: 1.5px;
            border-bottom: 1px solid #e2e8f0;
            padding-bottom: 1px;
            text-transform: uppercase;
            letter-spacing: 0.25px;
        }}
        p {{
            margin-bottom: 2px;
            text-align: justify;
        }}
        strong {{
            color: #1a365d;
        }}
        code {{
            font-family: "Courier New", Courier, monospace;
            font-size: 6.8pt;
            background: #edf2f7;
            padding: 0 2px;
        }}
        .arch-box {{
            background: #f7fafc;
            border: 1px solid #cbd5e0;
            border-radius: 3px;
            padding: 2px 5px;
            font-family: "Courier New", Courier, monospace;
            font-size: 6.0pt;
            line-height: 1.06;
            white-space: pre;
            margin: 2px 0;
            color: #2d3748;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 6.7pt;
            margin-top: 1.5px;
            margin-bottom: 2px;
        }}
        th, td {{
            border: 1px solid #cbd5e0;
            padding: 1.5px 4px;
            text-align: left;
            vertical-align: top;
        }}
        th {{
            background-color: #ebf8ff;
            color: #2b6cb0;
            font-weight: 700;
        }}
        tr:nth-child(even) {{
            background-color: #f7fafc;
        }}
        ul {{
            margin-left: 11px;
            margin-bottom: 1.5px;
        }}
        li {{
            margin-bottom: 0.8px;
        }}
        .grid-2 {{
            display: flex;
            gap: 8px;
        }}
        .grid-2 > div {{
            flex: 1;
        }}
        .badge {{
            font-weight: 700;
            font-size: 6.3pt;
            padding: 0 3px;
            border-radius: 2px;
        }}
        .done {{ background: #c6f6d5; color: #22543d; }}
        .prog {{ background: #feebc8; color: #744210; }}
        .todo {{ background: #e2e8f0; color: #2d3748; }}
        .thumb-row {{
            display: flex;
            gap: 8px;
            margin-top: 2px;
            margin-bottom: 2px;
        }}
        .thumb-card {{
            flex: 1;
            border: 1px solid #cbd5e0;
            border-radius: 3px;
            padding: 2px;
            background: #f7fafc;
            text-align: center;
        }}
        .thumb-card img {{
            width: 100%;
            height: 82px;
            object-fit: contain;
            background: #181818;
            border-radius: 2px;
            display: block;
        }}
        .thumb-caption {{
            font-size: 6.3pt;
            color: #4a5568;
            margin-top: 1px;
        }}
    </style>
</head>
<body>

    <div class="header">
        <div>
            <h1>SWE309 Cloud Computing — Week 9 Progress Report</h1>
            <p><strong>Group Name:</strong> Group L &nbsp;|&nbsp; <strong>Case Study:</strong> Company A Sdn. Bhd. Survey Service</p>
        </div>
        <div class="meta">
            <p><strong>Institution:</strong> Xiamen University Malaysia (XMUM)</p>
            <p><strong>Date:</strong> 27 November 2026 &nbsp;|&nbsp; <strong>Status:</strong> Mid-Work Review</p>
        </div>
    </div>

    <div class="section-title">1. Chosen Cloud Platform & Transparent Cost Comparison</div>
    <p>
        Group L selected <strong>Google Cloud Run (PaaS / Serverless Containers)</strong> in Singapore (<code>asia-southeast1</code>), paired with <strong>Cloud SQL (PostgreSQL)</strong> and <strong>Cloud Storage (GCS)</strong>. Checked <strong>27 Nov 2026</strong> via official AWS and GCP calculators (currency: <strong>USD</strong>; workload: 45,000 req/mo = 15k baseline + 30k peak at ~200 ms):
        <strong>GCP ($9.38/mo, ~MYR 42):</strong> Cloud Run uses its built-in managed HTTPS/TLS 1.3 endpoint and 2M-request/360k vCPU-s free tier (<strong>$0.00</strong>) + Cloud SQL <code>db-f1-micro</code> 10 GB (<strong>$9.28</strong>) + GCS 5 GB (<strong>$0.10</strong>).
        <strong>AWS EC2 Baseline ($30.86/mo, ~MYR 138, <code>ap-southeast-5</code> Malaysia):</strong> 1× <code>t4g.small</code> 730 hrs (<strong>$12.26</strong>) + 30 GB EBS gp3 (<strong>$2.40</strong>) + Application Load Balancer for HTTPS/scaling (<strong>$16.20</strong>), assuming self-managed DB on-instance. Cloud Run cuts costs by 69% and removes OS patching for the 3-person IT team.
    </p>

    <div class="section-title">2. Preliminary Architecture Sketch (with Trust Boundaries)</div>
    <div class="arch-box">[TRUST BOUNDARY 1: Public Internet]                                      [TRUST BOUNDARY 3: Staff Access]
  Survey Respondents --(HTTPS/TLS 1.3)--> [Built-in Cloud Run HTTPS] <--(HTTPS + Google IAP MFA)-- Support Desk / Staff
---------------------------------------------------------------------------------------------------------------------
[TRUST BOUNDARY 2: Google-Managed Zone (asia-southeast1)]
  [Cloud Run: Survey App (0->20 instances)] --(Private VPC)--> [Live Store: Cloud SQL (PostgreSQL, 3-yr PDPA)]
                                                                        | (Nightly Cloud Scheduler)
                                                                        v
  [Export Store: GCS Bucket (CSV Archive)] <--(Export CSV)-- [Batch Job: Cloud Run Job (Daily Aggregation)]</div>

    <div class="grid-2">
        <div>
            <div class="section-title">3. Work Completed & In Progress (with Evidence)</div>
            <ul>
                <li><span class="badge prog">In progress</span> <strong>Part C-I Prototype:</strong> Flask/SQLite app built with <code>Good</code>/<code>OK</code>/<code>Poor</code> validation, real stop/restart persistence (<em>Fig. 1</em>), logging, and CSV export; XMDrive upload and deployment plan pending.</li>
                <li><span class="badge done">Done</span> <strong>Part C-II Processing:</strong> Table 2 hand trace (10 valid) + 38-record PySpark 4.3.0 local run (Good: 17, OK: 8, Poor: 6; 100% match) (<em>Fig. 2</em>). PySpark local mode used to meet Part C-II; report assesses whether 500 rec/day needs distributed processing.</li>
                <li><span class="badge prog">In progress</span> <strong>Report (Parts A–C):</strong> Draft body ~2,480 words (final recount pending after Part C-I deployment plan).</li>
            </ul>
        </div>
        <div>
            <div class="section-title">4. Problems Encountered & Milestones / Risks</div>
            <ul>
                <li><strong>SQLite Lock Contention:</strong> Burst tests risked DB locks. <em>Fix:</em> Enabled SQLite WAL mode (<code>PRAGMA journal_mode=WAL</code>), 5,000 ms busy timeout, and <code>with</code> context managers in <code>database.py</code>; production uses Cloud SQL PostgreSQL.</li>
                <li><strong>Risk 1 (XMDrive &amp; Screenshots):</strong> CSV not yet uploaded to XMDrive. <em>Mitigation:</em> <strong>Sami Mahmuda</strong> uploads &amp; captures Fig. C.5 by <strong>1 Dec</strong>.</li>
                <li><strong>Risk 2 (Word-Count Penalty):</strong> Edits may breach 2,250–2,750 words (5% deduction). <em>Mitigation:</em> <strong>Fliss Mohamed Aziz</strong> runs audit by <strong>15 Dec</strong>.</li>
                <li><strong>Risk 3 (Signatures &amp; Pricing):</strong> Unverified links or missing signatures. <em>Mitigation:</em> <strong>Mehdi Askri</strong> collects Appendix 2 signatures &amp; checks links by <strong>18 Dec</strong>.</li>
            </ul>
        </div>
    </div>

    <div class="thumb-row">
        <div class="thumb-card">
            <img src="{THUMB_TEST}" alt="Real Restart Persistence Output">
            <div class="thumb-caption"><strong>Fig. 1:</strong> Real Flask stop/restart persistence check (<code>app.py</code> &amp; <code>survey.db</code>, 18 rows kept)</div>
        </div>
        <div class="thumb-card">
            <img src="{THUMB_SPARK}" alt="PySpark Aggregation Output">
            <div class="thumb-caption"><strong>Fig. 2:</strong> PySpark 4.3.0 final count table &amp; verification (<code>pyspark_job.py</code>)</div>
        </div>
    </div>

    <div class="section-title">5. Remaining Actions, Owners & Rebalanced Timeline (Weeks 10–13)</div>
    <table>
        <thead>
            <tr>
                <th style="width: 53%;">Action Item & Deliverable</th>
                <th style="width: 11%;">Status</th>
                <th style="width: 22%;">Named Owner</th>
                <th style="width: 14%;">Milestone</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td>Upload <code>survey_export_daily.csv</code> to XMDrive &amp; embed Fig. C.5 in Appendix 3</td>
                <td><span class="badge todo">To do</span></td>
                <td><strong>Sami Mahmuda</strong></td>
                <td>01 Dec (Wk 10)</td>
            </tr>
            <tr>
                <td>Finalize Part A-I/A-II (NIST, actors, XMDrive) &amp; collect signed Appendix 2 record</td>
                <td><span class="badge prog">In progress</span></td>
                <td><strong>Mehdi Askri</strong></td>
                <td>04 / 18 Dec</td>
            </tr>
            <tr>
                <td>Finalize Part A-III/C-II write-up &amp; draft final slides (<code>GrpL_ASG_SWE309_Slides.pptx</code>)</td>
                <td><span class="badge prog">In progress</span></td>
                <td><strong>Mohamed Amine Ellouzi</strong></td>
                <td>04 / 14 Dec</td>
            </tr>
            <tr>
                <td>Verify Part B-I official AWS/GCP calculators &amp; run final word-count check (2,250–2,750)</td>
                <td><span class="badge prog">In progress</span></td>
                <td><strong>Fliss Mohamed Aziz</strong></td>
                <td>11 / 15 Dec</td>
            </tr>
            <tr>
                <td>Complete Part B-II (PDPA, OpenStack) &amp; Part C-I cloud deployment plan write-up</td>
                <td><span class="badge prog">In progress</span></td>
                <td><strong>Dhouaibi Mahdi Mahdouch</strong></td>
                <td>11 Dec (Wk 11)</td>
            </tr>
            <tr>
                <td>Record backup live-demo video &amp; submit final PDF/Code zip (23 Dec) / Present (24 Dec)</td>
                <td><span class="badge todo">To do</span></td>
                <td><strong>All Members</strong></td>
                <td>20–24 Dec (Wk 13)</td>
            </tr>
        </tbody>
    </table>

    <div class="section-title">6. Provisional Contribution Allocation (20% Each = 100%)</div>
    <p><em>Shares are equal (20% each) because coding, PySpark processing, architecture, costing, and research were divided into five balanced work packages.</em></p>
    <table>
        <thead>
            <tr>
                <th style="width: 21%;">Member Name</th>
                <th style="width: 12%;">Student ID</th>
                <th style="width: 34%;">Work Completed to Date (Week 9)</th>
                <th style="width: 24%;">Evidence Location</th>
                <th style="width: 9%;">Share</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>Sami Mahmuda</strong></td>
                <td>CYS2409066</td>
                <td>Built Flask prototype (WAL/timeout), test suite, &amp; Part C-I screenshots</td>
                <td><code>survey_app/</code>, Fig. 1, Fig. C.1–C.4</td>
                <td><strong>20%</strong></td>
            </tr>
            <tr>
                <td><strong>Mohamed Amine Ellouzi</strong></td>
                <td>DSC2409073</td>
                <td>Built PySpark 4.3.0 pipeline, 38-row CSV, Table 2 trace, &amp; Part A-III</td>
                <td><code>data_processing/</code>, Fig. 2, Part A-III</td>
                <td><strong>20%</strong></td>
            </tr>
            <tr>
                <td><strong>Mehdi Askri</strong></td>
                <td>DSC2409068</td>
                <td>Drafted Part A-I/A-II (NIST, actors, XMDrive) &amp; compiled Progress Report</td>
                <td><code>GrpL_ASG_SWE309_TechnicalReport.md</code> (A-I/II)</td>
                <td><strong>20%</strong></td>
            </tr>
            <tr>
                <td><strong>Fliss Mohamed Aziz</strong></td>
                <td>SWE2402230</td>
                <td>Drafted Part B-I AWS EC2 vs. GCP Cloud Run costings &amp; currency table</td>
                <td><code>GrpL_ASG_SWE309_TechnicalReport.md</code> (Part B-I)</td>
                <td><strong>20%</strong></td>
            </tr>
            <tr>
                <td><strong>Dhouaibi Mahdi Mahdouch</strong></td>
                <td>SWE2404523</td>
                <td>Designed Part B-II architecture diagram, PDPA &amp; OpenStack comparison</td>
                <td><code>screenshots/arch_diagram_partB.png</code>, Part B-II</td>
                <td><strong>20%</strong></td>
            </tr>
            <tr style="background-color: #ebf8ff; font-weight: bold;">
                <td colspan="4" style="text-align: right;">TOTAL PROVISIONAL SHARE:</td>
                <td>100%</td>
            </tr>
        </tbody>
    </table>

</body>
</html>
"""

def generate_pdf():
    html_path = os.path.abspath("progress_report_temp.html")
    target_pdf = os.path.abspath("GrpL_ASG_SWE309_ProgressReport.pdf")
    temp_pdf = os.path.abspath("GrpL_ASG_SWE309_ProgressReport_Updated.pdf")

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(HTML_CONTENT)

    chrome_cmd = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "--headless=new",
        "--disable-gpu",
        "--allow-file-access-from-files",
        "--no-pdf-header-footer",
        f"--print-to-pdf={temp_pdf}",
        html_path
    ]

    subprocess.run(chrome_cmd, capture_output=True, text=True)
    if os.path.exists(temp_pdf):
        with open(temp_pdf, 'rb') as f:
            pdf_bytes = f.read()
        counts = re.findall(rb'/Count\s+(\d+)', pdf_bytes)
        try:
            os.replace(temp_pdf, target_pdf)
            print(f"SUCCESS: Updated {target_pdf} (File size: {os.path.getsize(target_pdf)} bytes, Pages: {counts})")
        except PermissionError:
            print(f"Original PDF is open; saved new version to {temp_pdf} (File size: {os.path.getsize(temp_pdf)} bytes, Pages: {counts})")
        if os.path.exists(html_path):
            os.remove(html_path)

if __name__ == "__main__":
    generate_pdf()
