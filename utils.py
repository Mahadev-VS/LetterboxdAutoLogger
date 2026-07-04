import re
import unicodedata


def make_slug(title):
    title = unicodedata.normalize("NFKD", title)
    title = title.encode("ascii", "ignore").decode()
    title = title.lower()
    title = re.sub(r"[^\w\s-]", "", title)
    title = re.sub(r"\s+", "-", title)
    title = re.sub(r"-+", "-", title)
    return title.strip("-")


def is_already_watched(page):
    watch_button = page.locator(".action-large.-watch .action")
    watch_button.wait_for()

    button_class = watch_button.get_attribute("class") or ""

    return "-on" in button_class


def open_by_slug(page, title):
    slug = make_slug(title)

    url = f"https://letterboxd.com/film/{slug}/"

    page.goto(url)

    page.wait_for_load_state("networkidle")

    return page.url

import re

def verify_year(page, expected_year):
    """
    Returns True if the movie page year matches expected_year.
    Otherwise returns False.
    """

    title = page.title()

    match = re.search(r"\((\d{4})\)", title)

    if not match:
        return False

    actual_year = int(match.group(1))

    #print(f"Expected: {expected_year} | Found: {actual_year}")

    return actual_year == int(expected_year)

from urllib.parse import quote

from playwright.sync_api import TimeoutError

def search_title(page, title):

    page.goto(f"https://letterboxd.com/search/{quote(title)}/")

    try:
        page.wait_for_selector(
            "a[href*='/film/']",
            timeout=3000
        )

    except TimeoutError:
        return False

    page.locator("a[href*='/film/']").first.click()

    page.wait_for_load_state("networkidle")

    return True

from urllib.parse import quote

def search_title_year(page, title, year):

    query = f"{title} {int(year)}"

    page.goto(f"https://letterboxd.com/search/{quote(query)}/")

    try:
        page.wait_for_selector(
            "a[href*='/film/']",
            timeout=3000
        )

    except TimeoutError:
        return False

    page.locator("a[href*='/film/']").first.click()

    page.wait_for_load_state("networkidle")

    return True

def click_watch(page):
    watch_button = page.locator(".action-large.-watch .action")
    watch_button.wait_for()

    button_class = watch_button.get_attribute("class") or ""

    if "-on" in button_class:
        return False

    watch_button.click()

    page.wait_for_timeout(500)

    button_class = watch_button.get_attribute("class") or ""

    return "-on" in button_class

def save_progress(index):
    with open("progress.txt", "w") as f:
        f.write(str(index))

import os

def log_failure(title, year, reason, url=""):

    file_exists = os.path.exists("failed_movies.csv")

    with open("failed_movies.csv", "a", encoding="utf-8", newline="") as f:

        if not file_exists or os.path.getsize("failed_movies.csv") == 0:
            f.write("movie_name,year,url,reason\n")

        f.write(f'"{title}",{int(year)},"{url}","{reason}"\n')