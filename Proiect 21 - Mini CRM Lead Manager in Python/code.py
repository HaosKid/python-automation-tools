import re
import csv

EMAIL_PATTERN = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"


def read_file(file):
    try:
        with open(file, "r", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except Exception as e:
        print(e)
        return []


def clean_data(content):
    cleaned_data = []
    seen = set()

    for row in content:
        cleaned_row = {}

        for key, value in row.items():
            if value is None:
                cleaned_row[key] = ""
            else:
                cleaned_row[key] = value.strip()

        cleaned_row["email"] = cleaned_row["email"].lower()

        email = cleaned_row["email"]

        if email != "":
            if email in seen:
                continue
            seen.add(email)

        cleaned_data.append(cleaned_row)

    return cleaned_data


def validate_email(data):
    validated_data = []

    for row in data:
        if re.fullmatch(EMAIL_PATTERN, row["email"]):
            row["valid_email"] = "Yes"
        else:
            row["valid_email"] = "No"

        validated_data.append(row)

    return validated_data


def score_status_calculator(data):
    content = []

    for row in data:
        score = 0
        role_lower = row["role"].lower()

        if row["valid_email"] == "Yes":
            score += 40

        for role in ["ceo", "founder", "owner"]:
            if role in role_lower:
                score += 20
                break

        for role in ["manager", "marketing", "sales"]:
            if role in role_lower:
                score += 15
                break

        if row["company"] != "":
            score += 10

        if row["website"] != "":
            score += 10

        score = min(score, 100)

        if score >= 80:
            status = "Hot"
            priority = "High"
        elif score >= 50:
            status = "Warm"
            priority = "Medium"
        else:
            status = "Cold"
            priority = "Low"

        row["score"] = score
        row["status"] = status
        row["priority"] = priority

        content.append(row)

    return content


def save_to_csv(file, data):
    headers = [
        "name",
        "email",
        "company",
        "role",
        "website",
        "valid_email",
        "score",
        "status",
        "priority"
    ]

    with open(file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(data)


def main():
    content = read_file("lead.csv")
    clean = clean_data(content)
    val_mail = validate_email(clean)
    score = score_status_calculator(val_mail)
    save_to_csv("clean_lead.csv", score)


if __name__ == "__main__":
    main()