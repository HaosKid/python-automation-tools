import csv
from openai import OpenAI
import time

def load_file(file):
    try:
        with open(file, "r", encoding="utf-8") as f:
            print("File loaded.")
            return list(csv.DictReader(f))
    except Exception as e:
        print(e)
        return []

def filter_lead(content):
    filtered_list = []
    for row in content:
        if row["valid_email"] == "Yes" and (row["status"] == "Warm" or row["status"] == "Hot"):
            filtered_list.append(row)
    print("Lead filtered.")
    return filtered_list

def generate_outreach(content, client):
    complete_lead = []
    print("Generating outreach...")
    try:
        for row in content:
            time.sleep(1)
            question = client.responses.create(
                model = "gpt-4.1-mini",
                input = f"""

                
Write two things for this person and DO NOT BREAK OR FORGET ANY RULE.

First:
Write a subject for this lead.

Second:
Write a message for this lead.

The subject must have the following rules:
- No clickbait.
- About solving a problem.
- Short. (about 4-5 words)
- Relevant to the person or company

The message must have the following rules:
- Friendly tone.
- Direct.
- Sounds Natural.
- Maximum 4 sentences.
- Not sounding salesy.
- Do not put at the end 'Best, your name' or anything like that.

Person:
Name: {row["name"]}
Role: {row["role"]}
Company: {row["company"]}

Goal:
Offer a simple automation service that saves time.

Model output:
Subject:content>Message:content

Example output:

Subject:Anna, simplify your workflow>Message:Hi Anna, I know how overwhelming running a startup can be. A simple automation could save you hours each week. Want to see how it might fit into your current setup? Let me know!

IMPORTANT!
There should be no space before and after '>'.
    """
            )
            rezultat = question.output_text.strip()
            try:
                rezultat_separat = rezultat.split(">", 1)
                subject = rezultat_separat[0].split(":", 1)
                message = rezultat_separat[1].split(":", 1)
                row["subject"] = subject[1].strip()
                row["message"] = message[1].strip()
                complete_lead.append(row)
                
            except Exception:
                print("Something went wrong with outreach parsing.")
                subject = "Quick idea"
                message = rezultat
                row["subject"] = subject
                row["message"] = message
                complete_lead.append(row)

        print("Outreach generated.")
        return complete_lead
    except Exception as e:
        print(e)
        return []
    
def save_csv(file, data):
    headers = [
        "name",
        "email",
        "company",
        "role",
        "website",
        "valid_email",
        "score",
        "status",
        "priority",
        "subject",
        "message"
    ]
    with open(file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(data)
        print("data saved.")



def main():
    client = OpenAI()
    raw_content = load_file("clean_lead.csv")
    filtered_content = filter_lead(raw_content)
    final_content = generate_outreach(filtered_content, client)
    save_csv("outreach.csv", final_content)

if __name__ == "__main__":
    main()