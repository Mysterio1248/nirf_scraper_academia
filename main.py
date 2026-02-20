# main.py

import argparse
from scraper import NIRFScraper
from config import DEFAULT_START_YEAR, DEFAULT_END_YEAR

def main():
    parser = argparse.ArgumentParser(
        description="Enterprise NIRF Ranking Scraper"
    )

    parser.add_argument(
        "--start",
        type=int,
        default=DEFAULT_START_YEAR,
        help="Start year (default: 2016)"
    )

    parser.add_argument(
        "--end",
        type=int,
        default=DEFAULT_END_YEAR,
        help="End year (default: 2025)"
    )

    parser.add_argument(
        "--format",
        type=str,
        default="json",
        help="Output format: json | csv | xlsx | all"
    )

    args = parser.parse_args()

    scraper = NIRFScraper(
        start_year=args.start,
        end_year=args.end,
        output_format=args.format
    )

    scraper.run()

if __name__ == "__main__":
    main()