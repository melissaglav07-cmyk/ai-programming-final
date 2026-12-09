"""
books_scraper.py
----------------
Isolated scraper for https://books.toscrape.com/ (a sandbox site built for
scraping practice).

It collects a small number of books (default 10) and saves them to a CSV file.
Each book is one row, and the column names can later become the columns of a
Supabase table (steps 3-5 of the assignment).

Setup:
    pip install requests beautifulsoup4

Run:
    python3 books_scraper.py                 # scrapes 10 books -> books.csv
    python3 books_scraper.py --limit 5       # scrapes 5 books
    python3 books_scraper.py --output out.csv
"""

from __future__ import annotations  # lets this run on Python 3.9

import argparse
import csv
import re
import time
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/"
HEADERS = {"User-Agent": "Mozilla/5.0 (student project - books scraper)"}
RATING_WORDS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def get_soup(url: str, session: requests.Session) -> BeautifulSoup:
    """Download a page and return it as parsed HTML."""
    response = session.get(url, headers=HEADERS, timeout=15)
    response.raise_for_status()
    response.encoding = "utf-8"  # avoids the "Â£" price glitch on this site
    return BeautifulSoup(response.text, "html.parser")


def parse_price(text: str) -> float | None:
    """'£51.77' -> 51.77"""
    match = re.search(r"[\d.]+", text)
    return float(match.group()) if match else None


def parse_stock(text: str) -> int:
    """'In stock (22 available)' -> 22 ; 'Out of stock' -> 0"""
    match = re.search(r"\((\d+) available\)", text)
    return int(match.group(1)) if match else 0


# ---------------------------------------------------------------------------
# Page parsers
# ---------------------------------------------------------------------------
def parse_listing_card(card, page_url: str) -> dict:
    """Pull the basic info shown on the catalogue page for one book."""
    link = card.select_one("h3 a")
    rating_tag = card.select_one("p.star-rating")
    rating_word = next(
        (c for c in rating_tag.get("class", []) if c in RATING_WORDS), None
    )

    return {
        "title": link["title"].strip(),
        "product_url": urljoin(page_url, link["href"]),
        "price": parse_price(card.select_one("p.price_color").get_text()),
        "rating": RATING_WORDS.get(rating_word),
    }


def parse_detail_page(soup: BeautifulSoup, page_url: str) -> dict:
    """Pull the extra info that only appears on a book's own page."""
    # Product information table (UPC, availability, etc.)
    table = {
        row.th.get_text(strip=True): row.td.get_text(strip=True)
        for row in soup.select("table.table tr")
    }

    # Description sits in the <p> right after the #product_description div
    description = None
    desc_header = soup.select_one("#product_description")
    if desc_header:
        desc_p = desc_header.find_next_sibling("p")
        description = desc_p.get_text(strip=True) if desc_p else None

    # Breadcrumb: Home > Books > <Category> > <Title>
    breadcrumb = soup.select("ul.breadcrumb li a")
    category = breadcrumb[2].get_text(strip=True) if len(breadcrumb) > 2 else None

    image = soup.select_one("div.item img")
    image_url = urljoin(page_url, image["src"]) if image else None

    availability_text = table.get("Availability", "")

    return {
        "upc": table.get("UPC"),
        "category": category,
        "in_stock": "In stock" in availability_text,
        "stock_count": parse_stock(availability_text),
        "description": description,
        "image_url": image_url,
    }


# ---------------------------------------------------------------------------
# Main scraping logic
# ---------------------------------------------------------------------------
def scrape_books(limit: int = 10, delay: float = 0.5) -> list[dict]:
    """
    Walk the catalogue pages until `limit` books are collected.
    `delay` = pause in seconds between requests, to be polite to the server.
    """
    books = []
    page_url = BASE_URL

    with requests.Session() as session:
        while page_url and len(books) < limit:
            print(f"Reading catalogue page: {page_url}")
            listing = get_soup(page_url, session)

            for card in listing.select("article.product_pod"):
                if len(books) >= limit:
                    break

                book = parse_listing_card(card, page_url)
                print(f"  [{len(books) + 1}/{limit}] {book['title']}")

                try:
                    detail = get_soup(book["product_url"], session)
                    book.update(parse_detail_page(detail, book["product_url"]))
                except requests.RequestException as err:
                    print(f"    Could not load detail page: {err}")

                books.append(book)
                time.sleep(delay)

            # Move to the next catalogue page if we still need more books
            next_link = listing.select_one("li.next a")
            page_url = urljoin(page_url, next_link["href"]) if next_link else None

    return books


def main():
    parser = argparse.ArgumentParser(description="Scrape books from books.toscrape.com")
    parser.add_argument("--limit", type=int, default=10, help="number of books to scrape (default 10)")
    parser.add_argument("--output", default="books.csv", help="output CSV file (default books.csv)")
    args = parser.parse_args()

    books = scrape_books(limit=args.limit)

    columns = [
        "title", "price", "rating", "category", "upc", "in_stock",
        "stock_count", "product_url", "image_url", "description",
    ]
    # utf-8-sig so Excel shows accents/special characters correctly
    with open(args.output, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(books)

    print(f"\nDone: saved {len(books)} books to {args.output}")


if __name__ == "__main__":
    main()
