# Practical Evidence Walkthrough & Screenshot Guide (Part C-I & C-II)
**Course:** SWE309 Cloud Computing | **Group:** Group L

This document provides the exact steps and console commands to capture all screenshots required by the assignment brief for the report appendices.

---

## 1. Prototype Screenshots Checklist (Part C-I)

The assignment brief (page 8) requires labelled screenshots of:
1. **The prototype running, with its source code structure.**
2. **A valid rating being saved (show it in the stored data, e.g. the database table or file) and an invalid rating being rejected.**
3. **The saved responses still present after the application is stopped and restarted.**
4. **The log entries for these requests, with one or two sentences on what they show.**
5. **The exported CSV file stored in XMDrive (`box.xmu.edu.my`).**

### How to capture these easily:

#### Step 1: Source code structure and app running
- In VS Code or your terminal, expand the `survey_app` folder showing:
  - `app.py`, `database.py`, `logger_config.py`, `templates/`, `static/`, `data/`, `logs/`, `exports/`.
- Run:
  ```bash
  python survey_app/app.py
  ```
- Take a screenshot of the terminal showing `Starting Company A Survey Service on http://127.0.0.1:5000 ...` alongside the VS Code file tree.
- Label: **Figure C.1: Source code structure and Flask service initialization.**

#### Step 2: Valid rating saved & invalid rating rejected
- Open `http://127.0.0.1:5000/` in your browser.
- Select **Good**, enter customer details, and click **Submit Survey**. You will see the green success banner: `Survey submitted successfully! Your Response ID is: r001 (Rating: Good).`
- Open `http://127.0.0.1:5000/admin` to show the response row rendered in the data table.
- To show invalid rating rejection: You can run `python survey_app/test_prototype.py` or inspect element on the browser to submit `Gd` or `5`, showing the red error banner: `Validation Rejected: Rating 'Gd' is invalid. Allowed ratings are only: Good, OK, Poor.`
- Label: **Figure C.2: Valid rating ingestion and server-side invalid rating rejection.**

#### Step 3: Persistence across restart
- Stop the running server in the terminal (`Ctrl + C`).
- Start it again: `python survey_app/app.py`.
- Refresh `http://127.0.0.1:5000/admin`. All previous responses remain intact in the table.
- Label: **Figure C.3: Persistent survey records retained in SQLite across cold service restart.**

#### Step 4: Application and request logs
- Open `survey_app/logs/survey_service.log`.
- Take a screenshot of the log lines showing incoming GET/POST requests, IP address `127.0.0.1`, successful commits, and `[WARNING] REJECTED SUBMISSION: Validation Rejected`.
- Caption text: *The logs demonstrate full request tracing with timestamps, distinguishing authorized 200 OK responses from rejected 400 Bad Request submissions.*
- Label: **Figure C.4: Rotating application log trace with structured error reporting.**

#### Step 5: Exported CSV stored in XMDrive
- Click the **⬇ Export CSV (for XMDrive)** button in `http://127.0.0.1:5000/admin` (or download `survey_app/exports/survey_export_daily.csv`).
- Log in to your XMUM XMDrive account at [box.xmu.edu.my](https://box.xmu.edu.my) using your student credentials.
- Upload `survey_export_daily.csv` into a folder named `SWE309_Daily_Reports`.
- Take a screenshot showing the file stored in your XMDrive web interface.
- Label: **Figure C.5: Exported daily CSV report uploaded to XMUM XMDrive cloud storage.**

---

## 2. Data Processing Evidence Checklist (Part C-II)

Run the full automated analysis and verification runner:
```bash
python data_processing/run_analysis.py
```
This prints the complete MapReduce stages and reconciliation:
1. **Stage 1 (Table 2 Hand Trace):** Displays the 3 input splits, lists excluded records (`r07` duplicate and `r11 Gd` invalid), emits key-value pairs, shuffle grouping, and final reduce output: Good: 5, OK: 3, Poor: 2 (Total: 10).
2. **Stage 2 (Extended 38-Record Dataset):** Displays deduplication of 3 duplicate IDs, rejection of 4 invalid entries, 3-partition RDD execution, and final aggregated totals:
   - Good: 17
   - OK: 8
   - Poor: 6
   - Total Valid Records: 31
3. **Automated Reconciliation:** Shows `100% RECONCILED AND VERIFIED`.

Take a screenshot of the terminal output of `run_analysis.py` to include in your report appendix!
- Label: **Figure C.6: Big data processing pipeline trace and ground-truth verification.**
