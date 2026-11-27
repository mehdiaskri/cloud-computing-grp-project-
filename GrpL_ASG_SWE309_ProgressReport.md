# SWE309 Cloud Computing — Week 9 Progress Report
**Group Name:** Group L | **Case Study:** Company A Sdn. Bhd. Survey Service  
**Institution:** Xiamen University Malaysia (XMUM) | **Date:** 27 November 2026 | **Status:** Mid-Work Review  

---

### 1. Chosen Cloud Platform & Transparent Cost Comparison
Group L selected **Google Cloud Run (PaaS / Serverless Containers)** in Singapore (`asia-southeast1`), paired with **Cloud SQL (PostgreSQL)** and **Cloud Storage (GCS)**. Checked **27 Nov 2026** via official AWS and GCP calculators (currency: **USD**; workload: 45,000 req/mo = 15k baseline + 30k peak at ~200 ms):
- **GCP ($9.38/mo, ~MYR 42):** Cloud Run uses its built-in managed HTTPS/TLS 1.3 endpoint and 2M-request/360k vCPU-s free tier (**$0.00**) + Cloud SQL `db-f1-micro` 10 GB (**$9.28**) + GCS 5 GB (**$0.10**).
- **AWS EC2 Baseline ($30.86/mo, ~MYR 138, `ap-southeast-5` Malaysia):** 1× `t4g.small` 730 hrs (**$12.26**) + 30 GB EBS gp3 (**$2.40**) + Application Load Balancer for HTTPS/scaling (**$16.20**), assuming self-managed DB on-instance. Cloud Run cuts costs by 69% and removes OS patching for the 3-person IT team.

---

### 2. Preliminary Architecture Sketch (with Trust Boundaries)
```
[TRUST BOUNDARY 1: Public Internet]                                      [TRUST BOUNDARY 3: Staff Access]
  Survey Respondents --(HTTPS/TLS 1.3)--> [Built-in Cloud Run HTTPS] <--(HTTPS + Google IAP MFA)-- Support Desk / Staff
---------------------------------------------------------------------------------------------------------------------
[TRUST BOUNDARY 2: Google-Managed Zone (asia-southeast1)]
  [Cloud Run: Survey App (0->20 instances)] --(Private VPC)--> [Live Store: Cloud SQL (PostgreSQL, 3-yr PDPA)]
                                                                        | (Nightly Cloud Scheduler)
                                                                        v
  [Export Store: GCS Bucket (CSV Archive)] <--(Export CSV)-- [Batch Job: Cloud Run Job (Daily Aggregation)]
```

---

### 3. Work Completed & In Progress (with Evidence)
- **In progress — Part C-I Prototype:** Flask/SQLite app built with `Good`/`OK`/`Poor` validation, real stop/restart persistence *(Fig. 1: PID 9376 -> 2560, 18 rows kept)*, logging, and CSV export; XMDrive upload and cloud deployment plan pending.
- **Done — Part C-II Processing:** Table 2 hand trace (10 valid) + 38-record PySpark 4.3.0 local run (`Good`: 17, `OK`: 8, `Poor`: 6; 100% match) *(Fig. 2)*. PySpark local mode used to meet Part C-II; report assesses whether 500 rec/day needs distributed processing.
- **In progress — Report (Parts A–C):** Draft body ~2,480 words (final recount pending after Part C-I deployment plan).

---

### 4. Problems Encountered & Milestones / Risks
- **SQLite Lock Contention:** Burst tests risked DB locks. *Fix:* Enabled SQLite WAL mode (`PRAGMA journal_mode=WAL`), 5,000 ms busy timeout, and `with` context managers in `database.py`; production uses Cloud SQL PostgreSQL.
- **Risk 1 (XMDrive & Screenshots):** CSV not yet uploaded to XMDrive. *Mitigation:* **Sami Mahmuda** uploads & captures Fig. C.5 by **1 Dec**.
- **Risk 2 (Word-Count Penalty):** Edits may breach 2,250–2,750 words (5% deduction). *Mitigation:* **Fliss Mohamed Aziz** runs audit by **15 Dec**.
- **Risk 3 (Signatures & Pricing):** Unverified links or missing signatures. *Mitigation:* **Mehdi Askri** collects Appendix 2 signatures & verifies links by **18 Dec**.

---

### 5. Remaining Actions, Owners & Rebalanced Timeline (Weeks 10–13)
| Action Item & Deliverable | Status | Named Owner | Milestone |
| :--- | :---: | :--- | :---: |
| Upload `survey_export_daily.csv` to XMDrive & embed Fig. C.5 in Appendix 3 | To do | **Sami Mahmuda** | 01 Dec (Wk 10) |
| Review Part A-I/A-II (NIST, actors, XMDrive) & collect signed Appendix 2 record | In progress | **Mehdi Askri** | 04 / 18 Dec |
| Review Part A-III (GFS/MapReduce/Bigtable) & draft final slides (`GrpL_ASG_SWE309_Slides.pptx`) | In progress | **Mohamed Amine Ellouzi** | 04 / 14 Dec |
| Verify Part B-I official AWS/GCP calculators & run final word-count check (2,250–2,750) | In progress | **Fliss Mohamed Aziz** | 11 / 15 Dec |
| Complete Part B-II (PDPA, OpenStack) & Part C-I cloud deployment plan write-up | In progress | **Dhouaibi Mahdi Mahdouch** | 11 Dec (Wk 11) |
| Record backup live-demo video & submit final PDF/Code zip (23 Dec) / Present (24 Dec) | To do | **All Members (Lead: Sami)** | 20–24 Dec (Wk 13) |

---

### 6. Provisional Week 9 Contribution Allocation (20% Each = 100%)
*Shares are equal (20% each) because coding, PySpark processing, architecture, costing, and research were divided into five balanced work packages.*
| Member Name | Student ID | Work Completed to Date (Week 9) | Evidence Location | Share |
| :--- | :---: | :--- | :--- | :---: |
| **Sami Mahmuda** | CYS2409066 | Built Flask prototype (WAL/timeout), test suite, & Part C-I screenshots | `survey_app/`, Fig. 1, Fig. C.1–C.4 | **20%** |
| **Mohamed Amine Ellouzi** | DSC2409073 | Built PySpark 4.3.0 pipeline, 38-row CSV, Table 2 trace, & Part A-III | `data_processing/`, Fig. 2, Part A-III | **20%** |
| **Mehdi Askri** | DSC2409068 | Drafted Part A-I/A-II (NIST, actors, XMDrive) & compiled Progress Report | `GrpL_ASG_SWE309_TechnicalReport.md` (A-I/II) | **20%** |
| **Fliss Mohamed Aziz** | SWE2402230 | Drafted Part B-I AWS EC2 vs. GCP Cloud Run costings & currency table | `GrpL_ASG_SWE309_TechnicalReport.md` (Part B-I) | **20%** |
| **Dhouaibi Mahdi Mahdouch** | SWE2404523 | Designed Part B-II architecture diagram, PDPA & OpenStack comparison | `screenshots/arch_diagram_partB.png`, Part B-II | **20%** |
| **TOTAL PROVISIONAL SHARE** | | | | **100%** |
