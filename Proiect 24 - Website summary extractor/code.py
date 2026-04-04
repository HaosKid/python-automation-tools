from openai import OpenAI
import requests
import csv
from bs4 import BeautifulSoup
import time

#loading the CSV file
def load_csv(file):
    try:
        with open(file, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            print("File loaded")
            return list(reader)
    
    except Exception as e:
        print(e)
        return []

#Filtering the leads with website.
def filter_website(content):
    lista_filtrata = list()
    for row in content:
        url = row["website"].strip()
        if url == "":
            lista_filtrata.append(row)
        elif not url.startswith("http"):
            url = "https://" + url
            row["website"] = url
            lista_filtrata.append(row)
        else:
            lista_filtrata.append(row)
    print("Website filtered")
    return lista_filtrata

#fetching website data.
def fetch_website(data):
    fetch_data = list()
    print("Fetching website...")
    for row in data:
        row["fetch"] = ""
        url = row["website"]
        if url != "":
            
            try:
                website = requests.get(url, timeout=10)
                if website.status_code == 200:
                    soup = BeautifulSoup(website.text, "html.parser")
                    body = soup.find("body")
                    if body is None:
                        body = ""
                    else:
                        fetch_text = body.get_text(separator=" ")
                        clean_text = fetch_text.replace("\n", " ")
                        clean_text = " ".join(clean_text.split())
                        row["fetch"] = clean_text.strip()[:3000]

            except Exception:

                print("Page not found!")
        fetch_data.append(row)


    print("Website fetched.")
    return fetch_data

def ai_summary(data, client):
    print("Sending data to OpenAI for summary...")
    complete_lead = []

    for row in data:
        row["SUMMARY"] = ""
        row["AUTOMATION"] = ""
        row["OUTREACH"] = ""

        if row["fetch"] != "":
            time.sleep(1)
            try:
                response = client.responses.create(
                    model = "gpt-4.1-mini",
                    input = f"""
    Read this company website text and return the result in exactly this format:

    SUMMARY: <short summary>
    AUTOMATION: <one useful automation idea>
    OUTREACH: <one cold outreach angle>

    Rules:
    - Keep each line short
    - Be practical and specific
    - Output only these 3 lines
    - Do not add bullets, numbering, labels outside this format

    Website text:
    {row["fetch"]}
        """
                )
                rezultat = response.output_text.strip()
                rezultat_splitted = rezultat.split("\n")
                for i in rezultat_splitted:
                    if ":" in i:
                        final_rezultat_splitted = i.split(":", 1)
                        row[final_rezultat_splitted[0].strip()] = final_rezultat_splitted[1].strip()
            except Exception as e:
                print(e)
        del row["fetch"]
        complete_lead.append(row)
            
    print("Summary generated.")
    return complete_lead

def save_csv(data, file):
    header = [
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
        "message",
        "SUMMARY",
        "AUTOMATION",
        "OUTREACH"
    ]
    with open(file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=header)
        writer.writeheader()
        writer.writerows(data)
        print("data saved.")

def main():
    client = OpenAI()
    raw_content = load_csv("clean_lead.csv")
    data = filter_website(raw_content)
    fetched_data = fetch_website(data)
    final_data = ai_summary(fetched_data, client)
    save_csv(final_data, "lead_research.csv")



if __name__ == "__main__":
    main()