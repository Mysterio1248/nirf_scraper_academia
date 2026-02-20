# utils.py

import requests
import time
import re
from bs4 import BeautifulSoup
from config import REQUEST_TIMEOUT, RATE_LIMIT_SECONDS
from logger import get_logger

logger = get_logger("utils")

# -----------------------------
# Persistent Session (important)
# -----------------------------
session = requests.Session()

session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Connection": "keep-alive",
    "Referer": "https://www.nirfindia.org/"
})


# -----------------------------
# Safe Request with Retry
# -----------------------------
def safe_request(url: str, retries: int = 3):
    for attempt in range(retries):
        try:
            response = session.get(
                url,
                timeout=REQUEST_TIMEOUT,
                allow_redirects=True
            )

            # ✅ If 200 → success
            if response.status_code == 200:
                time.sleep(RATE_LIMIT_SECONDS)
                return response

            # ✅ If 404 → do NOT retry
            if response.status_code == 404:
                logger.info(f"404 Not Found (skipping): {url}")
                return None

            # Retry only for server errors
            if response.status_code in [403, 429, 500, 502, 503]:
                logger.warning(
                    f"Attempt {attempt+1}: Status {response.status_code} for {url}"
                )
                time.sleep(2 ** attempt)
                continue

            return None

        except requests.RequestException as e:
            logger.warning(
                f"Attempt {attempt+1} failed for {url} | {e}"
            )
            time.sleep(2 ** attempt)

    logger.error(f"Final failure: {url}")
    return None

# -----------------------------
# Parse Ranking Table
# -----------------------------
def parse_table(html: str):
    soup = BeautifulSoup(html, "lxml")  # faster parser

    table = soup.find("table")
    if not table:
        return None

    rows = table.find_all("tr")

    data = []
    for row in rows:
        cols = [col.get_text(strip=True) for col in row.find_all(["th", "td"])]
        if cols:
            data.append(cols)

    if len(data) <= 1:
        return None

    headers = data[0]
    records = data[1:]

    return headers, records