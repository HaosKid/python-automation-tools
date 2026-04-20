# Luxury Resale Monitor

Track luxury handbag listings across multiple resale websites. Scrapes product data daily, detects sold items, new listings, and price changes, and exports everything to CSV with snapshot comparison.

## What It Does

This tool monitors luxury resale websites and tracks changes over time:

- **Scrapes product listings** — Extracts brand, name, price, and unique product ID from multiple sites.
- **Detects sold items** — Compares today's data with yesterday's snapshot. If a product disappears, it's marked as sold.
- **Detects new listings** — Identifies products that appeared since the last run.
- **Tracks price changes** — Flags any product whose price went up or down.
- **Records date first seen** — Logs when each product first appeared on the site.

## How It Works

1. Reads site configurations from `websites.json` (URLs, CSS selectors, pagination).
2. Opens each site with Selenium and scrapes all product listings across all pages.
3. Loads the previous snapshot from CSV (if one exists).
4. Compares old vs new data by unique product ID.
5. Reports sold items, new items, and price changes.
6. Saves the new snapshot as CSV for the next run.

## Architecture

The scraper uses a **config-based approach** — adding a new website requires zero code changes. Just add a new entry to `websites.json` with the site's URL and CSS selectors.

```
├── code.py              # Main script
├── websites.json        # Site configurations (URLs + selectors)
├── CollectorSquare/     # Data folder per site
│   ├── CollectorSquare.csv   # Latest snapshot
│   └── 2026-04-15 14.30.csv  # Previous snapshots (auto-renamed)
├── Wardow/
│   ├── Wardow.csv
│   └── ...
└── credentials.json     # Google Sheets API credentials (optional)
```

## Requirements

- Python 3.10+
- Google Chrome or Brave Browser

### Install Dependencies

```bash
pip install selenium gspread
```

## Configuration

### websites.json

Each website entry contains the URL, CSS selectors for product elements, and the pagination selector:

```json
[
    {
        "name": "CollectorSquare",
        "url": "https://www.collectorsquare.com/de/taschen/?limit=120",
        "selectors": {
            "lista": "ul.product-list-ul",
            "product": "li.product[data-product-code]",
            "brand": "span[itemprop='brand']",
            "name": "p.text-sm a",
            "price": "span[itemprop='price']",
            "id": "data-product-code"
        },
        "next_page": "a[rel='next']"
    }
]
```

To add a new site, inspect the page HTML, identify the selectors, and add a new entry. No code changes needed.

## Usage

```bash
python code.py
```

Run daily (manually or via Task Scheduler / cron) to track changes over time.

### Schedule Daily Run (Windows Task Scheduler)

1. Open Task Scheduler
2. Create Basic Task
3. Set trigger to "Daily" at your preferred time
4. Action: Start a Program
5. Program: `python`
6. Arguments: `C:\path\to\code.py`

### Schedule Daily Run (Linux/Mac)

```bash
crontab -e
# Add this line:
0 9 * * * cd /path/to/project && python code.py
```

## Output

**Console output after each run:**

```
Website: CollectorSquare
Items found: 3741
Broken items: 25
Pages: 35

SOLD: Hermès - Kelly 35 cm handbag (9880)
NEW: Chanel - Classic Flap Medium (5200)
PRICE DOWN: Gucci Marmont (3100 -> 2800)
```

**CSV output per site:**

| Id | Name | Brand | Price | FirstSeen |
|----|------|-------|-------|-----------|
| 428741 | Kelly 35 cm handbag | Hermès | 9880 | 2026-04-15 |
| 426226 | 31 shoulder bag | Chanel | 2950 | 2026-04-16 |

## Tech Stack

- **Selenium** — Browser automation for scraping dynamic content
- **gspread** — Google Sheets integration (optional)
- **CSV** — Local data storage and snapshot comparison
- **JSON** — Configuration files for sites and preferences
