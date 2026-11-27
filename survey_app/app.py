from flask import Flask, render_template, request, redirect, url_for, flash, send_file, jsonify
import uuid
import os
from logger_config import logger
from database import init_db, save_response, get_all_responses, get_response_by_id, export_to_csv, VALID_RATINGS

app = Flask(__name__)
app.secret_key = "company-a-secret-key-swe309-groupl"

# Initialize SQLite database on startup
init_db()
logger.info("Survey service initialized. SQLite database connected.")

@app.before_request
def log_request_info():
    logger.info(f"Incoming Request: {request.method} {request.path} from IP: {request.remote_addr}")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit_survey():
    rating = request.form.get("rating", "").strip()
    customer_name = request.form.get("customer_name", "").strip() or "Anonymous"
    customer_email = request.form.get("customer_email", "").strip() or "N/A"
    comments = request.form.get("comments", "").strip()
    ip_addr = request.remote_addr

    # Generate unique response ID (e.g. r01, r02 or uuid-prefixed)
    existing_count = len(get_all_responses())
    response_id = f"r{existing_count + 1:03d}"

    logger.info(f"Processing submission - Proposed ID: {response_id}, Rating: '{rating}', Customer: '{customer_name}'")

    if rating not in VALID_RATINGS:
        error_msg = f"Validation Rejected: Rating '{rating}' is invalid. Allowed ratings are only: {', '.join(sorted(VALID_RATINGS))}."
        logger.warning(f"REJECTED SUBMISSION: {error_msg} | Request data: {request.form}")
        flash(error_msg, "danger")
        return render_template("index.html", error=error_msg, form_data=request.form), 400

    try:
        timestamp = save_response(response_id, customer_name, customer_email, rating, comments, ip_addr)
        success_msg = f"Survey submitted successfully! Your Response ID is: {response_id} (Rating: {rating})."
        logger.info(f"SUCCESSFUL SUBMISSION: Saved {response_id} with rating '{rating}' to SQLite database at {timestamp}.")
        flash(success_msg, "success")
        return render_template("index.html", success=success_msg, response_id=response_id)
    except Exception as e:
        logger.error(f"DATABASE ERROR saving response {response_id}: {str(e)}")
        flash(f"System error: {str(e)}", "danger")
        return render_template("index.html", error=str(e)), 500

@app.route("/admin")
def admin_portal():
    search_id = request.args.get("search_id", "").strip()
    if search_id:
        record = get_response_by_id(search_id)
        responses = [record] if record else []
        logger.info(f"Support Desk Lookup for Response ID: '{search_id}' - Found: {record is not None}")
    else:
        responses = get_all_responses()
        logger.info(f"Admin / Staff review accessed. Total records retrieved: {len(responses)}")
    
    return render_template("admin.html", responses=responses, search_id=search_id)

@app.route("/export")
def export_csv():
    try:
        filepath = export_to_csv()
        logger.info(f"CSV Export executed successfully: {filepath}")
        return send_file(filepath, as_attachment=True, download_name="survey_export_daily.csv")
    except Exception as e:
        logger.error(f"Error exporting CSV: {str(e)}")
        flash(f"Export error: {str(e)}", "danger")
        return redirect(url_for("admin_portal"))

@app.route("/api/health")
def health():
    return jsonify({"status": "healthy", "service": "Company A Survey Service", "version": "1.0.0"})

if __name__ == "__main__":
    logger.info("Starting Company A Survey Service on http://127.0.0.1:5000 ...")
    app.run(host="127.0.0.1", port=5000, debug=False)
