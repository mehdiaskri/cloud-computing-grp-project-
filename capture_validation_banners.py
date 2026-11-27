import os
import subprocess
import sys

sys.path.insert(0, os.path.abspath("survey_app"))
from app import app

SCREENSHOT_DIR = os.path.abspath("screenshots")
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

def take_browser_screenshot(file_url, output_filename, window_size="1200,800"):
    output_path = os.path.join(SCREENSHOT_DIR, output_filename)
    cmd = [
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        f"--window-size={window_size}",
        f"--screenshot={output_path}",
        file_url
    ]
    subprocess.run(cmd, capture_output=True)
    print(f"Captured: {output_filename} ({os.path.getsize(output_path)} bytes)")
    return output_path

def main():
    client = app.test_client()

    # 1. Invalid rating submission -> captures red banner
    res_bad = client.post("/submit", data={
        "customer_name": "Test Account (Invalid)",
        "customer_email": "test@error.com",
        "rating": "Gd",
        "comments": "Testing invalid abbreviation input"
    })
    
    css_abs_path = os.path.abspath("survey_app/static/style.css").replace("\\", "/")
    bad_html = res_bad.data.decode("utf-8").replace('/static/style.css', f'file:///{css_abs_path}')
    temp_bad_path = os.path.abspath("temp_rejected.html")
    with open(temp_bad_path, "w", encoding="utf-8") as f:
        f.write(bad_html)

    take_browser_screenshot(f"file:///{temp_bad_path.replace(os.sep, '/')}", "01b_invalid_rating_rejected_alert.png")
    if os.path.exists(temp_bad_path):
        os.remove(temp_bad_path)

    # 2. Valid rating submission -> captures green banner
    res_good = client.post("/submit", data={
        "customer_name": "Siti Nurhaliza (Kuala Lumpur)",
        "customer_email": "siti.nurhaliza@example.my",
        "rating": "Good",
        "comments": "The 24/7 online survey service is very responsive and smooth."
    })
    good_html = res_good.data.decode("utf-8").replace('/static/style.css', f'file:///{css_abs_path}')
    temp_good_path = os.path.abspath("temp_success.html")
    with open(temp_good_path, "w", encoding="utf-8") as f:
        f.write(good_html)

    take_browser_screenshot(f"file:///{temp_good_path.replace(os.sep, '/')}", "01c_valid_rating_saved_alert.png")
    if os.path.exists(temp_good_path):
        os.remove(temp_good_path)

    print("Banner screenshots successfully captured!")

if __name__ == "__main__":
    main()
