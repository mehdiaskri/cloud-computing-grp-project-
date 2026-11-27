# Company A Survey Service - Cloud Computing Practical Implementation
**Course:** SWE309 Cloud Computing  
**Group:** Group L  
**Members:** Mehdi Askri, Amin Ellouzi, Aziz Fliss, Mahdi Dhouibi, Sami Mahmuda  
**Institution:** Xiamen University Malaysia (XMUM)  

---

## Directory Overview
```
├── survey_app/
│   ├── app.py                 # Flask web application & REST routes
│   ├── database.py            # SQLite database schema, insert & export logic
│   ├── logger_config.py       # Rotating file logger setup (logs/survey_service.log)
│   ├── test_prototype.py      # Automated demonstration & test suite
│   ├── templates/
│   │   ├── index.html         # Customer survey form (Good, OK, Poor)
│   │   └── admin.html         # Staff review, support desk lookup & CSV export portal
│   ├── static/
│   │   └── style.css          # Responsive styling
│   ├── data/
│   │   └── survey.db          # SQLite persistent database file
│   ├── logs/
│   │   └── survey_service.log # Request and application log file
│   └── exports/
│       └── survey_export_daily.csv # Exported CSV file for XMDrive upload
│
└── data_processing/
    ├── survey_data_35_records.csv # Extended dataset with duplicates and invalid values
    ├── pyspark_job.py             # PySpark DataFrame / RDD batch processing pipeline
    └── run_analysis.py            # Complete runner (Table 2 trace + 38-record verification)
```

---

## 1. How to Run the Survey Prototype (Part C-I)

### Prerequisites
Python 3.10+ installed with Flask:
```bash
pip install flask
```

### Option A: Run Automated Test & Demonstration Suite
This executes all tests, validates inputs, simulates restarts, checks logs, and exports CSV:
```bash
python survey_app/test_prototype.py
```

### Option B: Run Live Interactive Web Server
```bash
python survey_app/app.py
```
Open your browser at:
- **Survey Form:** `http://127.0.0.1:5000/`
- **Staff / Support Desk Portal:** `http://127.0.0.1:5000/admin`
- **Direct CSV Export:** `http://127.0.0.1:5000/export`
- **Health Check API:** `http://127.0.0.1:5000/api/health`

---

## 2. How to Run the Big Data Processing Pipeline (Part C-II)

### Prerequisites
To run the automated analysis with full Table 2 hand trace and extended dataset reconciliation:
```bash
python data_processing/run_analysis.py
```

### To run via PySpark (local mode):
```bash
pip install pyspark
python data_processing/pyspark_job.py
```

Expected output confirms:
- Deduplication: 3 duplicate submissions removed (`r007`, `r014`, `r022`).
- Validation: 4 invalid ratings rejected (`r011 Gd`, `r019 5`, `r027 Excellent`, `r033 NA`).
- Final Counts: Good: 17, OK: 8, Poor: 6 (Total: 31 valid records). 100% matched!
