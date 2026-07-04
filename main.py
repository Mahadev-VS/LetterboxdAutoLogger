from playwright.sync_api import sync_playwright
import os
import requests
import sys
import time
from importer import load_movies, run_import

from config import CDP_URL
from rich_ui import (
    show_brave_detected,
    show_connected,
    show_loaded_movies,
    show_resume_progress,
    show_summary,
)


# ---------------------------
# Load movies
# ---------------------------
movies = load_movies("movies.csv")[:20]

show_loaded_movies(len(movies))
# ---------------------------
# Resume progress
# ---------------------------

START = 0

if os.path.exists("progress.txt"):
    with open("progress.txt", "r") as f:
        text = f.read().strip()

        if text.isdigit():
            START = int(text)

show_resume_progress(START)

def check_brave():

    try:
        requests.get(
            f"{CDP_URL}/json/version",
            timeout=2
        ) 

        show_brave_detected()

    except requests.exceptions.RequestException:

        print("\n❌ Brave is not running in debugging mode.\n")

        print("Start Brave using:\n")

        print(r'"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe" --remote-debugging-port=9222')

        input("\nPress Enter to exit...")

        sys.exit()
# ---------------------------
# Connect to Brave
# ---------------------------
start_time = time.time()
check_brave()

with sync_playwright() as p:

    browser = p.chromium.connect_over_cdp(CDP_URL)

    context = browser.contexts[0]

    page = context.new_page()

    show_connected()

    run_import(page, movies, START)
    elapsed = int(time.time() - start_time)
    hours = elapsed // 3600
    minutes = (elapsed % 3600) // 60
    seconds = elapsed % 60
    with open("progress.txt") as f:
        progress = f.read().strip()

    show_summary(progress, hours, minutes, seconds)
    input("\nPress Enter to exit...")
