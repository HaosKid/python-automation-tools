# AI Outreach Generator

Automatically generate personalized cold outreach emails for your leads using AI. Takes a CSV of scored leads, filters for high-quality prospects, and creates a custom subject line and message for each one.

## What It Does

This tool filters your leads to only target warm and hot prospects with valid emails, then uses OpenAI's GPT-4.1-mini to generate:

- **Subject Line** — Short, relevant, non-clickbait (4-5 words).
- **Message** — Friendly, direct, natural-sounding cold outreach (max 4 sentences).

Each message is tailored to the lead's name, role, and company.

## How It Works

1. Loads scored leads from a CSV file.
2. Filters for leads with valid emails and a status of "Warm" or "Hot".
3. Sends each lead's info to OpenAI to generate a personalized subject and message.
4. Parses the AI response with fallback handling if the format is unexpected.
5. Saves the results to a new CSV file.

## Requirements

- Python 3.10+
- An OpenAI API key set as an environment variable (`OPENAI_API_KEY`)

### Install Dependencies

```bash
pip install openai
```

## Input Format

The input CSV (`clean_lead.csv`) should have at least these columns:

| name | email | company | role | website | valid_email | score | status | priority |
|------|-------|---------|------|---------|-------------|-------|--------|----------|

This tool is designed to work with the output of the [Lead Cleaner & Scorer](../lead-cleaner-scorer/) project.

## Usage

```bash
export OPENAI_API_KEY=your_api_key
python outreach_generator.py
```

## Output

Generates `outreach.csv` with all original columns plus:

| subject | message |
|---------|---------|

## Example

**Input row:**

| name | role | company | status |
|------|------|---------|--------|
| Anna Weber | Marketing Manager | BrightBox Studio | Hot |

**Output (added columns):**

| subject | message |
|---------|---------|
| Anna, simplify your workflow | Hi Anna, I know how busy marketing at BrightBox must keep you. A simple automation could save you hours each week on repetitive tasks. Want to see how it might fit into your current setup? Let me know! |
