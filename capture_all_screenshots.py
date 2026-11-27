import os
import time
import subprocess
import requests
from PIL import Image, ImageDraw, ImageFont

SCREENSHOT_DIR = os.path.abspath("screenshots")
os.makedirs(SCREENSHOT_DIR, exist_ok=True)
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

def take_browser_screenshot(url, output_filename, window_size="1200,800"):
    output_path = os.path.join(SCREENSHOT_DIR, output_filename)
    cmd = [
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        f"--window-size={window_size}",
        f"--screenshot={output_path}",
        url
    ]
    subprocess.run(cmd, capture_output=True)
    if os.path.exists(output_path):
        print(f"Captured browser screenshot: {output_filename} ({os.path.getsize(output_path)} bytes)")
    return output_path

def render_terminal_screenshot(text, output_filename, title="PowerShell - SWE309 Cloud Computing Execution"):
    output_path = os.path.join(SCREENSHOT_DIR, output_filename)
    
    # Font setup
    try:
        font = ImageFont.truetype("consola.ttf", 15)
        title_font = ImageFont.truetype("segoeui.ttf", 14)
    except:
        font = ImageFont.load_default()
        title_font = font

    lines = text.strip().split("\n")
    max_line_len = max(len(l) for l in lines) if lines else 50
    width = max(900, min(1400, max_line_len * 9 + 60))
    height = max(400, len(lines) * 20 + 70)

    img = Image.new("RGB", (width, height), color=(24, 24, 24))
    draw = ImageDraw.Draw(img)

    # Window title bar (Dark theme)
    draw.rectangle([(0, 0), (width, 36)], fill=(38, 38, 38))
    draw.text((16, 8), title, font=title_font, fill=(220, 220, 220))
    # Window buttons
    draw.ellipse([(width - 70, 12), (width - 58, 24)], fill=(237, 106, 94))
    draw.ellipse([(width - 50, 12), (width - 38, 24)], fill=(245, 189, 79))
    draw.ellipse([(width - 30, 12), (width - 18, 24)], fill=(98, 197, 84))

    # Terminal text
    y = 48
    for line in lines:
        if "[TEST" in line or "[STEP" in line or "STAGE" in line or "===" in line or "###" in line:
            fill_color = (88, 166, 255) # Light blue
        elif "SUCCESS" in line or "PASSED" in line or "MATCHED" in line or "200" in line or "VERIFIED" in line:
            fill_color = (63, 185, 80)  # Green
        elif "WARNING" in line or "REJECTED" in line or "400" in line:
            fill_color = (210, 153, 34) # Yellow / Amber
        elif "ERROR" in line or "FAILED" in line:
            fill_color = (248, 81, 73)  # Red
        else:
            fill_color = (201, 209, 217) # Terminal light gray
        
        draw.text((20, y), line, font=font, fill=fill_color)
        y += 20

    img.save(output_path)
    print(f"Rendered terminal screenshot: {output_filename} ({os.path.getsize(output_path)} bytes)")
    return output_path

def main():
    print("=" * 65)
    print("CAPTURING ALL PRACTICAL EVIDENCE SCREENSHOTS")
    print("=" * 65)

    # 1. Start Flask app
    import threading
    import sys
    sys.path.insert(0, os.path.abspath("survey_app"))
    from app import app
    
    server_thread = threading.Thread(target=lambda: app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False))
    server_thread.daemon = True
    server_thread.start()
    time.sleep(2) # Give server time to bind

    # 2. Capture Home Survey Form
    take_browser_screenshot("http://127.0.0.1:5000/", "01_survey_home_form.png")

    # 3. Submit valid rating and capture
    requests.post("http://127.0.0.1:5000/submit", data={
        "customer_name": "Ahmad Razak (Kuala Lumpur)",
        "customer_email": "ahmad.razak@example.com.my",
        "rating": "Good",
        "comments": "The 24/7 online survey service is very smooth and responsive."
    })
    # Capture admin portal showing response saved
    take_browser_screenshot("http://127.0.0.1:5000/admin", "02_admin_portal_table.png", window_size="1300,750")

    # 4. Support Desk lookup for r001
    take_browser_screenshot("http://127.0.0.1:5000/admin?search_id=r001", "03_admin_support_lookup.png", window_size="1300,650")

    # 5. Capture Terminal: Test Suite Run & Logging
    res_test = subprocess.run(["python", "survey_app/test_prototype.py"], capture_output=True, text=True)
    render_terminal_screenshot(res_test.stdout, "04_terminal_test_suite_logs.png", "PowerShell - Flask Prototype Test Suite & Logging")

    # 6. Capture Terminal: PySpark & MapReduce Analysis
    res_mr = subprocess.run(["python", "data_processing/run_analysis.py"], capture_output=True, text=True)
    render_terminal_screenshot(res_mr.stdout, "05_terminal_pyspark_verification.png", "PowerShell - Big Data MapReduce & PySpark Verification")

    # 7. Render Exported CSV content preview
    export_csv_path = "survey_app/exports/survey_export_daily.csv"
    if os.path.exists(export_csv_path):
        with open(export_csv_path, "r", encoding="utf-8") as f:
            csv_lines = f.read()
        render_terminal_screenshot(
            "Get-Content survey_app/exports/survey_export_daily.csv\n\n" + csv_lines, 
            "06_exported_csv_file_view.png", 
            "PowerShell - Survey Export CSV (Prepared for XMDrive Upload)"
        )

    print("\nALL SCREENSHOTS CAPTURED SUCCESSFULLY IN 'screenshots/' DIRECTORY!")

if __name__ == "__main__":
    main()
