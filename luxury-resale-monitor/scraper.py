from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import json
import csv
from pathlib import Path
import os
import datetime


def extract_items(link, listaf, product, namef, brandf, pricef, next_page, web_name, id_attr):
    options = Options()
    options.binary_location = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"

    driver = webdriver.Chrome(options=options)
    driver.get(link)

    wait = WebDriverWait(driver, 30)
    product_list = []
    broken_items = 0
    pages = 1

    while True:
        lista = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, listaf)))
        items = lista.find_elements(By.CSS_SELECTOR, product)

        for item in items:
            try:
                name = item.find_element(By.CSS_SELECTOR, namef).text
                brand = item.find_element(By.CSS_SELECTOR, brandf).text
                price = item.find_element(By.CSS_SELECTOR, pricef).text
                price = price.replace(" ", "").replace("€", "").replace(",", ".")
                the_id = item.get_attribute(id_attr)

                product_list.append({
                    "id": the_id,
                    "name": name,
                    "brand": brand,
                    "price": price,
                    "date_first_seen": str(datetime.datetime.now().date())
                })

            except:
                broken_items += 1

        try:
            next_button = driver.find_element(By.CSS_SELECTOR, next_page)
            driver.execute_script("arguments[0].click();", next_button)
            pages += 1
        except:
            break

    print(f"Website: {web_name}\nItems found: {len(product_list)}\nBroken items: {broken_items}\nPages: {pages}\n")

    driver.quit()
    return product_list


def load_websites(file):
    try:
        with open(file, "r") as f:
            return json.load(f)
    except:
        print("Failed to load websites.json")
        return []


def save_to_csv(file, content, folder):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H.%M")

    os.makedirs(folder, exist_ok=True)

    if os.path.isfile(file):
        os.rename(file, f"{folder}/{timestamp}.csv")

    with open(file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Id", "Name", "Brand", "Price", "FirstSeen"])
        for item in content:
            writer.writerow([item["id"], item["name"], item["brand"], item["price"], item["date_first_seen"]])


def load_old_file(file):
    items = []
    try:
        with open(file, "r", encoding="utf-8") as f:
            content = csv.reader(f)
            next(content)
            for row in content:
                items.append({
                    "id": row[0],
                    "name": row[1],
                    "brand": row[2],
                    "price": row[3],
                    "date_first_seen": row[4]
                })
    except:
        print("No old file found. First run.")

    return items


def compare(old_data, new_data):
    old_dict = {}
    new_dict = {}

    for item in old_data:
        old_dict[item["id"]] = item

    for item in new_data:
        new_dict[item["id"]] = item

    sold = 0
    new_items = 0
    price_changed = 0

    # Sold - was in old, not in new
    for id in old_dict:
        if id not in new_dict:
            print(f"SOLD: {old_dict[id]['brand']} - {old_dict[id]['name']} ({old_dict[id]['price']})")
            sold += 1

    # New - in new, not in old
    for id in new_dict:
        if id not in old_dict:
            print(f"NEW: {new_dict[id]['brand']} - {new_dict[id]['name']} ({new_dict[id]['price']})")
            new_items += 1

    # Price changed
    for id in new_dict:
        if id in old_dict:
            try:
                new_price = float(new_dict[id]["price"])
                old_price = float(old_dict[id]["price"])
                if new_price > old_price:
                    print(f"PRICE UP: {new_dict[id]['name']} ({old_price} -> {new_price})")
                    price_changed += 1
                elif new_price < old_price:
                    print(f"PRICE DOWN: {new_dict[id]['name']} ({old_price} -> {new_price})")
                    price_changed += 1
            except:
                pass

    print(f"\nSummary: {sold} sold, {new_items} new, {price_changed} price changes\n")


def preserve_first_seen(old_data, new_data):
    old_dict = {}
    for item in old_data:
        old_dict[item["id"]] = item

    for item in new_data:
        if item["id"] in old_dict:
            item["date_first_seen"] = old_dict[item["id"]]["date_first_seen"]


def main():
    websites = load_websites("websites.json")

    for site in websites:
        items = extract_items(
            site["url"],
            site["selectors"]["lista"],
            site["selectors"]["product"],
            site["selectors"]["name"],
            site["selectors"]["brand"],
            site["selectors"]["price"],
            site["next_page"],
            site["name"],
            site["selectors"]["id"]
        )

        folder = site["name"]
        csv_file = f"{folder}/{folder}.csv"

        old_data = load_old_file(csv_file)
        compare(old_data, items)
        preserve_first_seen(old_data, items)
        save_to_csv(csv_file, items, folder)


if __name__ == "__main__":
    main()
