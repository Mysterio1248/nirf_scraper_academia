# scraper.py

import os
import pandas as pd
from config import BASE_DOMAIN, OUTPUT_DIR
from utils import safe_request, parse_table
from logger import get_logger
from js_extractor import JSDataTableExtractor

logger = get_logger("scraper")


class NIRFScraper:

    def __init__(self, start_year: int, end_year: int, output_format: str):
        self.start_year = start_year
        self.end_year = end_year
        self.output_format = output_format.lower()
        os.makedirs(OUTPUT_DIR, exist_ok=True)

        # Single browser instance
        self.js_extractor = JSDataTableExtractor(headless=True)

    # -------------------------------------------------
    # Canonical Categories
    # -------------------------------------------------
    def get_candidate_categories(self):
        return [
            "Overall",
            "Engineering",
            "Management",
            "Pharmacy",
            "Medical",
            "Law",
            "Architecture",
            "Dental",
            "Research",
            "University",
            "College",
            "Innovation"
        ]

    # -------------------------------------------------
    # Static Scraping (fallback only)
    # -------------------------------------------------
    def scrape_category_static(self, year: int, category: str):
        url = f"{BASE_DOMAIN}/Rankings/{year}/{category}RankingALL.html"
        logger.info(f"Static fallback scraping {year} - {category}")

        response = safe_request(url)
        if not response or response.status_code != 200:
            return None

        parsed = parse_table(response.text)
        if not parsed:
            return None

        headers, records = parsed
        df = pd.DataFrame(records, columns=headers)
        df["Year"] = year
        df["Category"] = category

        return df

    # -------------------------------------------------
    # Save DataFrame
    # -------------------------------------------------
    def save_dataframe(self, df: pd.DataFrame, year: int, category: str):
        file_base = f"{year}_{category}"

        formats = []

        if self.output_format == "all":
            formats = ["json", "csv", "xlsx"]
        else:
            formats = [self.output_format]

        for fmt in formats:

            if fmt == "json":
                path = os.path.join(OUTPUT_DIR, f"{file_base}.json")
                df.to_json(path, orient="records", indent=2, force_ascii=False)

            elif fmt == "csv":
                path = os.path.join(OUTPUT_DIR, f"{file_base}.csv")
                df.to_csv(path, index=False)

            elif fmt in ["xlsx", "excel"]:
                path = os.path.join(OUTPUT_DIR, f"{file_base}.xlsx")
                df.to_excel(path, index=False, engine="openpyxl")

            else:
                raise ValueError(f"Unsupported format: {fmt}")

            logger.info(f"Saved {path}")

    # -------------------------------------------------
    # Main Runner
    # -------------------------------------------------
    def run(self):

        master_data = []
        categories = self.get_candidate_categories()

        # Start browser once
        self.js_extractor.start()

        try:
            for year in range(self.start_year, self.end_year + 1):

                logger.info(f"Processing year: {year}")

                for category in categories:

                    url = f"{BASE_DOMAIN}/Rankings/{year}/{category}RankingALL.html"

                    # Try JS extraction first (primary method)
                    try:
                        data = self.js_extractor.extract_datatable(url=url)
                    except Exception as e:
                        logger.warning(f"JS extraction failed: {year}-{category} | {e}")
                        data = None

                    if data:
                        df = pd.DataFrame(data, columns=["Name", "City", "State"])
                    else:
                        # Fallback to static scraping
                        df = self.scrape_category_static(year, category)

                        if df is None:
                            logger.info(f"No data available for {year} - {category}")
                            continue

                    df["Year"] = year
                    df["Category"] = category

                    master_data.append(df)
                    self.save_dataframe(df, year, category)

        finally:
            # Always close browser safely
            self.js_extractor.stop()

        # -------------------------------------------------
        # Save Master Dataset
        # -------------------------------------------------
        if master_data:
            master_df = pd.concat(master_data, ignore_index=True)

            formats = []
            if self.output_format == "all":
                formats = ["json", "csv", "xlsx"]
            else:
                formats = [self.output_format]

            for fmt in formats:

                if fmt == "json":
                    path = os.path.join(OUTPUT_DIR, "NIRF_MASTER.json")
                    master_df.to_json(path, orient="records", indent=2, force_ascii=False)

                elif fmt == "csv":
                    path = os.path.join(OUTPUT_DIR, "NIRF_MASTER.csv")
                    master_df.to_csv(path, index=False)

                elif fmt in ["xlsx", "excel"]:
                    path = os.path.join(OUTPUT_DIR, "NIRF_MASTER.xlsx")
                    master_df.to_excel(path, index=False, engine="openpyxl")

                else:
                    raise ValueError(f"Unsupported format: {fmt}")

                logger.info(f"Master dataset saved: {path}")
        else:
            logger.warning("No data scraped.")