# config.py

BASE_DOMAIN = "https://www.nirfindia.org"
RANKING_PATH = "/Rankings/{year}/"

DEFAULT_START_YEAR = 2016
DEFAULT_END_YEAR = 2025

REQUEST_TIMEOUT = 15
REQUEST_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

OUTPUT_DIR = "output"

LOG_FILE = "nirf_scraper.log"
LOG_LEVEL = "INFO"

RATE_LIMIT_SECONDS = 1