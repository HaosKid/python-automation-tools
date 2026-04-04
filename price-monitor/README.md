# Price Monitor

Track product prices on any e-commerce page. Scrapes current prices, compares them against the last snapshot, and reports price changes, new products, and removed products.

## What It Does

This tool monitors a product listing page and detects three types of changes between runs:

- **Price Changes** — Flags any product whose price went up or down.
- **New Products** — Identifies products that were added since the last check.
- **Removed Products** — Identifies products that are no longer listed.

## How It Works

1. Fetches the product listing page.
2. Extracts product names and prices from the HTML.
3. Saves current prices to a CSV file.
4. Compares against the previous snapshot (if one exists).
5. Prints a report of all changes.
6. Updates the snapshot for the next run.

## Requirements

- Python 3.10+

### Install Dependencies

```bash
pip install requests beautifulsoup4
```

## Usage

```bash
python price_monitor.py
```

Run it manually anytime, or schedule it with cron (Linux/Mac) or Task Scheduler (Windows) to automate daily checks.

### Example: Run Daily at 9 AM (Linux/Mac)

```bash
crontab -e
# Add this line:
0 9 * * * cd /path/to/project && python price_monitor.py >> price_log.txt
```

## Output

**First run** — Creates the initial price snapshot (`prices_old.csv`).

**Subsequent runs** — Prints changes to the console:

```
Price changed:
Rubber Ball Toy: €12.99 > €9.99

New product:
Rope Chew Toy > €7.49

Removed product:
Plush Squeaker Duck
```

## Adapting to Other Websites

The scraper targets specific HTML classes in `extract_content()`. To monitor a different site, update the CSS selectors for the product name and price elements to match the target page structure.
