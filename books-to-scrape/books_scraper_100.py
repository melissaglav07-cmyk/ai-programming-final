"""
Scrape 100 NEW books from https://books.toscrape.com/ and ADD them to
books.csv and the Supabase 'books' table. Books you already have are
kept and skipped, so each run builds on the last one.

Run (from the scraper folder, next to upload_to_supabase.py and .env):
    python3 books_scraper_100.py          # adds 100 new books
    python3 books_scraper_100.py 500      # adds books until there are 500 in total

Change HOW_MANY below to scrape a different number.
"""

import csv
import os
import sys
import time
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

from upload_to_supabase import save_to_supabase

HOW_MANY = 100
BASE = "https://books.toscrape.com/catalogue/"
RATINGS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
COLUMNS = ["title", "price", "rating", "category", "upc", "in_stock",
           "stock_count", "product_url", "image_url", "description"]


def get_soup(url):
    response = requests.get(url, timeout=20)
    response.raise_for_status()
    response.encoding = "utf-8"  # so the £ sign reads correctly
    return BeautifulSoup(response.text, "html.parser")


def scrape_book(url):
    soup = get_soup(url)
    main = soup.select_one("div.product_main")

    # the product information table (UPC, availability, ...)
    info = {row.th.get_text(strip=True): row.td.get_text(strip=True)
            for row in soup.select("table.table-striped tr")}
    availability = info.get("Availability", "")          # e.g. "In stock (22 available)"
    digits = "".join(ch for ch in availability if ch.isdigit())

    rating_word = main.select_one("p.star-rating")["class"][1]   # e.g. "Three"
    description_tag = soup.select_one("#product_description + p")
    category = soup.select("ul.breadcrumb li a")[2].get_text(strip=True)
    image = urljoin(url, soup.select_one("div.item.active img")["src"])

    return {
        "title": main.h1.get_text(strip=True),
        "price": float(main.select_one("p.price_color").get_text(strip=True).lstrip("£Â")),
        "rating": RATINGS.get(rating_word),
        "category": category,
        "upc": info.get("UPC"),
        "in_stock": availability.lower().startswith("in stock"),
        "stock_count": int(digits) if digits else 0,
        "product_url": url,
        "image_url": image,
        "description": description_tag.get_text(strip=True) if description_tag else "",
    }


def load_existing(path="books.csv"):
    """Books already in books.csv (empty list if the file doesn't exist yet)."""
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    return [{(k or "").strip().lower(): v for k, v in r.items()} for r in rows]


def main():
    existing = load_existing()
    have_urls = {b.get("product_url") for b in existing}
    have_titles = {b.get("title") for b in existing}
    print(f"Found {len(existing)} books already in books.csv - they will be kept and skipped.")

    # "python3 books_scraper_100.py 500" -> keep going until there are 500 books in total
    how_many = HOW_MANY
    if len(sys.argv) > 1 and sys.argv[1].isdigit():
        how_many = max(int(sys.argv[1]) - len(existing), 0)
        print(f"Target is {sys.argv[1]} books in total, so scraping {how_many} new ones.")
    if how_many == 0:
        print("You already have that many books. Nothing to do.")
        return

    new_books = []
    page = 1
    while len(new_books) < how_many and page <= 50:     # the site has 50 pages
        page_url = f"{BASE}page-{page}.html"            # 20 books per page
        print(f"Reading list page {page} ...")
        soup = get_soup(page_url)
        links = [(urljoin(page_url, a["href"]), a.get("title"))
                 for a in soup.select("article.product_pod h3 a")]
        for link, title in links:
            if len(new_books) >= how_many:
                break
            if link in have_urls or title in have_titles:
                continue                                 # skip books we already saved
            new_books.append(scrape_book(link))
            print(f"  {len(new_books):>3}. {new_books[-1]['title']}")
            time.sleep(0.2)                              # be polite to the website
        page += 1

    # add the new books to the end of books.csv (old rows stay)
    write_header = not os.path.exists("books.csv")
    # keep the same column order as the existing file
    fieldnames = list(existing[0].keys()) if existing else COLUMNS
    with open("books.csv", "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        if write_header:
            writer.writeheader()
        writer.writerows(new_books)
    print(f"Added {len(new_books)} new books to books.csv "
          f"(now {len(existing) + len(new_books)} in total)")

    # Supabase: new books are added, existing rows are left in place
    save_to_supabase(new_books)


if __name__ == "__main__":
    main()
