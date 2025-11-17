import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

def scrape_page(page_num):
    url = BASE_URL.format(page_num)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")
    results = []

    for book in books:
        title = book.h3.a["title"]

        price = book.find("p", class_="price_color").text
        price = price.replace("£", "").replace("Â", "").strip()
        price = float(price)


        rating = book.p["class"][1]   # e.g., "Three"

        results.append({
            "title": title,
            "price": price,
            "rating": rating
        })

    return results

def scrape_all(pages=5):
    all_books = []
    for i in range(1, pages + 1):
        print(f"Scraping page {i}...")
        page_data = scrape_page(i)
        all_books.extend(page_data)
        time.sleep(1)
    return all_books

import os

if __name__ == "__main__":
    # Make sure the data directory exists
    os.makedirs("../data", exist_ok=True)

    data = scrape_all(5)
    df = pd.DataFrame(data)
    df.to_csv("data/products.csv", index=False)
    print("Saved to data/products.csv")
    import os
print("Saving to:", os.path.abspath("data/products.csv"))
