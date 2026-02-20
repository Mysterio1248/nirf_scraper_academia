# NIRF Enterprise Scraper (V1.0.0)

A production-grade Playwright-based JavaScript-executing scraper for extracting full NIRF RankingALL datasets (2016–2025).

This system captures complete institutional datasets directly from client-side DataTables memory (including thousands of rows that do not appear in static HTML).

---

## 🚀 Overview

The official NIRF RankingALL pages use client-side DataTables rendering.  
Traditional scraping methods (requests + BeautifulSoup) only retrieve 100 visible rows.

This scraper solves that by:

- Executing JavaScript using Playwright
- Extracting full in-memory DataTable datasets
- Supporting multiple years and categories
- Exporting results in JSON, CSV, XLSX, or all formats
- Generating a master combined dataset

---

## ✨ Features

- Full DataTables JavaScript extraction
- Single browser lifecycle optimization (high performance)
- Multi-year support (2016–2025)
- Multi-category support
- Automatic fallback for unavailable categories
- Multi-format export:
  - JSON
  - CSV
  - XLSX (Excel)
  - ALL (exports all formats simultaneously)
- Master dataset generation
- CLI-based execution
- Structured logging
- Versioned architecture (V1.0.0)

---

## 🏗 Project Structure
nirf_scraper/
│
├── main.py
├── scraper.py
├── js_extractor.py
├── utils.py
├── logger.py
├── config.py
├── requirements.txt
├── README.md
└── output/ (auto-created)

---

# 🛠 Installation Guide (Step-by-Step)

Follow these steps carefully to avoid errors.

---

## 1️⃣ Clone the Repository

git clone https://github.com/YOUR_USERNAME/your-repo-name.git
cd your-repo-name


---

## 2️⃣ Create Virtual Environment (Recommended)

### Windows
python -m venv venv
venv\Scripts\activate


### Mac/Linux
python3 -m venv venv
source venv/bin/activate


---

## 3️⃣ Install Dependencies

pip install -r requirements.txt


---

## 4️⃣ Install Playwright Browsers (IMPORTANT)

Playwright requires browser binaries separately.

Run:
python -m playwright install

If you skip this step, you will get:
BrowserType.launch: Executable doesn't exist


---

## 5️⃣ Verify Installation

You should now have:

- Python installed
- Playwright installed
- Chromium downloaded
- No missing dependency errors

---

# ▶ Usage Guide

---

## Basic Usage

Scrape a single year in JSON format:

python main.py --start 2025 --end 2025 --format json


---

## Export CSV

python main.py --start 2025 --end 2025 --format csv


---

## Export Excel (.xlsx)

python main.py --start 2025 --end 2025 --format xlsx


---

## Export All Formats (Recommended)


python main.py --start 2025 --end 2025 --format all

This generates:

- JSON
- CSV
- XLSX

for every category and master dataset.

---

## Scrape Multiple Years


python main.py --start 2020 --end 2025 --format all


---

# 📁 Output Structure

All files are saved inside:


output/

Example:


output/
2025_Overall.json
2025_Engineering.csv
2025_Management.xlsx
...
NIRF_MASTER.json
NIRF_MASTER.csv
NIRF_MASTER.xlsx


---

# 📊 What Data Is Extracted?

Each record contains:

- Name
- City
- State
- Year
- Category

The master dataset combines all categories and years.

---

# ⚠ Important Notes

- Some categories may not exist for certain years.
- Research and University categories may not be available in 2025.
- Pages rely on client-side rendering — Playwright execution is mandatory.
- Output folder is excluded from Git by default.

---

# 🧠 Technical Architecture

- Playwright executes JavaScript
- DataTables memory extracted using:
  
  $('#tableID').DataTable().data().toArray()


- Single browser instance reused for performance
- Graceful fallback to static scraping
- Structured logging system

---

# 🔧 Troubleshooting

---

### ❌ Error: Browser executable doesn't exist

Fix:
python -m playwright install


---

### ❌ Unicode logging error on Windows

Avoid special Unicode symbols in logs.

---

### ❌ 404 for some categories

This is expected for years where category does not exist.

---

# 🔖 Version

Current version: **v1.0.0**

This version includes:

- JS DataTables extraction
- Multi-format export
- Master dataset generation
- Optimized browser lifecycle

---

# 📜 License

MIT License.

---
