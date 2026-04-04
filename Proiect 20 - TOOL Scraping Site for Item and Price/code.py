import requests
from bs4 import BeautifulSoup
import csv
import os
import shutil

def fetch_page(url):
    site = requests.get(url)
    if site.status_code == 200:
        return site.text
    else:
        print("acest site nu este disponibil")
        return ""

def extract_content(site):
    soup = BeautifulSoup(site, "html.parser")
    table = soup.find_all(
        "div",
        {
            "class": "card__text product-item__text gutter-top--regular gutter-bottom--regular spacing--xlarge remove-empty-space text-align--left"
        },
    )

    content = []

    for line in table:
        name_tag = line.find(
            "span",
            {
                "class": "text-animation--underline-thin text-size--large text-weight--bold"
            },
        )
        price_tag = line.find(
            "span",
            {
                "class": "product-price--original"
            },
        )

        if not name_tag or not price_tag:
            continue

        content.append([name_tag.text.strip(), price_tag.text.strip()])

    print(f"Products found: {len(content)}\n")
    return content

def save_to_csv(content, file):
    with open(file, "w", newline="", encoding="utf-8") as f:
        scrie = csv.writer(f)
        scrie.writerow(["Item", "Price"])

        for item in content:
            scrie.writerow([item[0], item[1]])

def check_old_price(old_file, new_file):
    if os.path.isfile(old_file):
        old_list = {}
        new_list = {}

        try:
            with open(old_file, "r", encoding="utf-8") as old, open(new_file, "r", encoding="utf-8") as new:
                vechi = csv.reader(old)
                nou = csv.reader(new)

                next(vechi)
                next(nou)

                for i in vechi:
                    old_list[i[0]] = i[1]

                for i in nou:
                    new_list[i[0]] = i[1]

                for item in old_list:
                    if item in new_list and old_list[item] != new_list[item]:
                        print(f"Price changed:\n{item}: {old_list[item]} > {new_list[item]}\n")

                for item in new_list:
                    if item not in old_list:
                        print(f"New product:\n{item} > {new_list[item]}\n")

                for item in old_list:
                    if item not in new_list:
                        print(f"Removed product:\n{item}\n")

        except Exception as e:
            print(e)

        shutil.copyfile(new_file, old_file)

    else:
        shutil.copyfile(new_file, old_file)
        print("Nu exista fisier vechi. A fost creat primul snapshot.")

def main():
    site = fetch_page("https://apaw.dog/collections/spielen")
    content = extract_content(site)
    save_to_csv(content, "prices.csv")
    check_old_price("prices_old.csv", "prices.csv")

if __name__ == "__main__":
    main()