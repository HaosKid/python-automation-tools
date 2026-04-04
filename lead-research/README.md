# Lead Research Tool

Automatically research your leads by scraping their company websites and generating AI-powered summaries, automation ideas, and outreach angles.

## What It Does

This tool takes a CSV file of leads, visits each lead's website, extracts the page content, and sends it to OpenAI's GPT-4.1-mini to generate three things per lead:

- **Summary** — A short description of what the company does.
- **Automation Idea** — A practical automation suggestion relevant to that business.
- **Outreach Angle** — A cold outreach idea tailored to the company.

The results are saved to a new CSV file, ready for outreach.

## How It Works

1. Loads leads from a CSV file.
2. Normalizes website URLs (adds `https://` if missing).
3. Fetches and cleans each lead's website content.
4. Sends the content to OpenAI for analysis.
5. Parses the AI response and saves everything to a new CSV.

## Requirements

- Python 3.10+
- An OpenAI API key set as an environment variable (`OPENAI_API_KEY`)

### Install Dependencies

```bash
pip install openai requests beautifulsoup4
```

## Input Format

The input CSV (`clean_lead.csv`) should have at least these columns:

| name | email | company | role | website | valid_email | score | status | priority |
|------|-------|---------|------|---------|-------------|-------|--------|----------|

## Usage

```bash
export OPENAI_API_KEY=your_api_key
python lead_research.py
```

## Output

Generates `lead_research.csv` with all original columns plus:

| SUMMARY | AUTOMATION | OUTREACH |
|---------|------------|----------|

## Example

**Input row:**

| name | company | website |
|------|---------|---------|
| John Smith | BrightBox Studio | https://brightboxstudio.com |

**Output (added columns):**

| SUMMARY | AUTOMATION | OUTREACH |
|---------|------------|----------|
| Digital design agency specializing in branding and web design. | Automate client onboarding forms and project intake. | Offer to streamline their design request pipeline with a simple intake bot. |
