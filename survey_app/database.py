import sqlite3
import csv
import os
from datetime import datetime

DB_DIR = os.path.join(os.path.dirname(__file__), "data")
os.makedirs(DB_DIR, exist_ok=True)
DB_PATH = os.path.join(DB_DIR, "survey.db")

EXPORT_DIR = os.path.join(os.path.dirname(__file__), "exports")
os.makedirs(EXPORT_DIR, exist_ok=True)

VALID_RATINGS = {"Good", "OK", "Poor"}

def get_db_connection():
    conn = sqlite3.connect(DB_PATH, timeout=10.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA busy_timeout=5000;")
    return conn

def init_db():
    with get_db_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS survey_responses (
                response_id TEXT PRIMARY KEY,
                customer_name TEXT,
                customer_email TEXT,
                rating TEXT NOT NULL,
                comments TEXT,
                submitted_at TEXT NOT NULL,
                ip_address TEXT
            )
        """)
        conn.commit()

def save_response(response_id, customer_name, customer_email, rating, comments, ip_address):
    # Strict validation: accept ONLY 'Good', 'OK', or 'Poor'
    if rating not in VALID_RATINGS:
        raise ValueError(f"Invalid rating: '{rating}'. Accepted values are: {', '.join(sorted(VALID_RATINGS))}.")
    
    submitted_at = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
    with get_db_connection() as conn:
        conn.execute("""
            INSERT INTO survey_responses (response_id, customer_name, customer_email, rating, comments, submitted_at, ip_address)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (response_id, customer_name, customer_email, rating, comments, submitted_at, ip_address))
        conn.commit()
    return submitted_at

def get_all_responses():
    with get_db_connection() as conn:
        rows = conn.execute("SELECT * FROM survey_responses ORDER BY submitted_at DESC").fetchall()
    return rows

def get_response_by_id(response_id):
    with get_db_connection() as conn:
        row = conn.execute("SELECT * FROM survey_responses WHERE response_id = ?", (response_id,)).fetchone()
    return row

def export_to_csv(filename="survey_export_daily.csv"):
    filepath = os.path.join(EXPORT_DIR, filename)
    with get_db_connection() as conn:
        rows = conn.execute("SELECT response_id, rating, submitted_at FROM survey_responses ORDER BY submitted_at ASC").fetchall()
    
    with open(filepath, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["response_id", "rating", "submitted_at"])
        for row in rows:
            writer.writerow([row["response_id"], row["rating"], row["submitted_at"]])
            
    return filepath
