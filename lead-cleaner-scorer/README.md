# Lead Cleaner & Scorer

Clean, validate, and score raw leads from a CSV file. Removes duplicates, validates email addresses, and assigns each lead a priority score based on their role, company, and contact quality.

## What It Does

Takes a messy CSV of leads and outputs a clean, scored version ready for outreach:

- **Cleans Data** — Strips whitespace, normalizes emails to lowercase, removes duplicates.
- **Validates Emails** — Checks each email against a regex pattern and flags it as valid or invalid.
- **Scores Leads** — Assigns a score (0-100) based on email validity, role seniority, and available company info.
- **Prioritizes** — Labels each lead as Hot/Warm/Cold with High/Medium/Low priority.

## How It Works

1. Loads raw leads from a CSV file.
2. Strips whitespace from all fields and removes duplicate emails.
3. Validates each email with a regex pattern.
4. Calculates a lead score based on:
   - Valid email: +40 points
   - Senior role (CEO, Founder, Owner): +20 points
   - Mid-level role (Manager, Marketing, Sales): +15 points
   - Company name present: +10 points
   - Website present: +10 points
5. Assigns status and priority based on score.
6. Saves the cleaned and scored data to a new CSV.

## Requirements

- Python 3.10+
- No external dependencies (uses only standard library)

## Input Format

The input CSV (`lead.csv`) should have at least these columns:

| name | email | company | role | website |
|------|-------|---------|------|---------|

## Usage

```bash
python lead_cleaner.py
```

## Output

Generates `clean_lead.csv` with cleaned data plus new columns:

| valid_email | score | status | priority |
|-------------|-------|--------|----------|

### Scoring Breakdown

| Score | Status | Priority |
|-------|--------|----------|
| 80-100 | Hot | High |
| 50-79 | Warm | Medium |
| 0-49 | Cold | Low |

## Example

**Input row:**

| name | email | company | role | website |
|------|-------|---------|------|---------|
|  John Smith  | JOHN@BRIGHTBOX.COM | BrightBox Studio | CEO | https://brightbox.com |

**Output:**

| name | email | company | role | website | valid_email | score | status | priority |
|------|-------|---------|------|---------|-------------|-------|--------|----------|
| John Smith | john@brightbox.com | BrightBox Studio | CEO | https://brightbox.com | Yes | 80 | Hot | High |
