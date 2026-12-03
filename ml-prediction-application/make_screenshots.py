"""Takes the report screenshots: starts `streamlit run app.py`, enters the test cases in
Chromium (Playwright), clicks Predict and saves the page.

Usage: pip install playwright && python3 make_screenshots.py
"""
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

from predictor import LABELS
from tests.test_app import TABLE_CASES

HERE = Path(__file__).resolve().parent
OUT = HERE / "screenshots"
CHROME = "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"  # used if present
PORT = 8531
URL = f"http://localhost:{PORT}"

# screenshot file -> index in TABLE_CASES (None = the start page before any input)
SHOTS = {
    "01_app_start.png": None,
    "02_prediction_pass.png": 0,
    "03_prediction_fail.png": 1,
    "04_invalid_input.png": 4,
    "test3_hard_working_low_gpa.png": 2,
    "test4_boundary_values.png": 3,
    "test6_invalid_combination.png": 5,
}


def start_server():
    proc = subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", "app.py", "--server.headless", "true",
         "--server.port", str(PORT), "--browser.gatherUsageStats", "false", "--client.toolbarMode", "viewer"],
        cwd=HERE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(60):
        try:
            urllib.request.urlopen(f"{URL}/_stcore/health", timeout=1)
            return proc
        except OSError:
            time.sleep(0.5)
    proc.kill()
    raise RuntimeError("streamlit did not start")


def fill_form(page, values):
    for name, value in values.items():
        if name == "part_time_job":
            page.locator("[data-testid=stSelectbox] button[aria-label=Open]").click()
            page.get_by_role("option", name=value, exact=True).click()
        else:
            box = page.get_by_label(LABELS[name], exact=True)
            box.fill(str(value))
    page.get_by_role("button", name="Predict").click()
    page.wait_for_selector("[data-testid=stAlert]")
    time.sleep(0.8)
    expander = page.get_by_text("Record sent to the model")
    if expander.count():
        expander.click()
        time.sleep(0.5)


def main():
    OUT.mkdir(exist_ok=True)
    server = start_server()
    try:
        with sync_playwright() as p:
            kwargs = {"executable_path": CHROME} if os.path.exists(CHROME) else {}
            browser = p.chromium.launch(**kwargs)
            for name, idx in SHOTS.items():
                page = browser.new_page(viewport={"width": 1280, "height": 1200}, device_scale_factor=1)
                page.goto(URL)
                page.wait_for_selector("text=Student Exam Result Predictor")
                page.get_by_role("button", name="Predict").wait_for()
                time.sleep(1)
                if idx is not None:
                    fill_form(page, TABLE_CASES[idx][1])
                page.screenshot(path=str(OUT / name), full_page=True)
                print("saved", name)
                page.close()
            browser.close()
    finally:
        server.terminate()


if __name__ == "__main__":
    main()
