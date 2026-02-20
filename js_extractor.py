# js_extractor.py

from playwright.sync_api import sync_playwright
from logger import get_logger

logger = get_logger("js_extractor")


class JSDataTableExtractor:

    def __init__(self, headless: bool = True):
        self.headless = headless
        self.playwright = None
        self.browser = None
        self.page = None

    # ----------------------------------------
    # Start Browser (Call Once)
    # ----------------------------------------
    def start(self):
        logger.info("Starting Playwright browser...")

        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=self.headless)
        self.page = self.browser.new_page()

    # ----------------------------------------
    # Stop Browser (Call Once)
    # ----------------------------------------
    def stop(self):
        logger.info("Closing Playwright browser...")

        if self.browser:
            self.browser.close()

        if self.playwright:
            self.playwright.stop()

    # ----------------------------------------
    # Extract DataTable
    # ----------------------------------------
    def extract_datatable(self, url: str):

        if not self.page:
            raise RuntimeError("Browser not started. Call start() first.")

        logger.info(f"Navigating to: {url}")

        self.page.goto(url, wait_until="networkidle")

        # Wait for any table to appear
        self.page.wait_for_selector("table")

        # Auto-detect first DataTable instance
        data = self.page.evaluate("""
            () => {
                var tables = $.fn.dataTable.tables();
                if (tables.length === 0) return null;

                return $(tables[0])
                    .DataTable()
                    .data()
                    .toArray();
            }
        """)

        if not data:
            logger.warning("No DataTable found on page.")
            return None

        logger.info(f"Extracted {len(data)} rows.")
        return data