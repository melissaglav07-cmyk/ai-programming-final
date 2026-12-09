"""
Upload scraped books to Supabase.

Usage:
    python upload_to_supabase.py              # uploads books.csv
    python upload_to_supabase.py --test       # only tests the connection

Or call it from books_scraper.py after scraping:
    from upload_to_supabase import save_to_supabase
    save_to_supabase(books)   # books = list of dicts with the scraper's columns

Needs a .env file next to this script containing:
    SUPABASE_URL=https://your-project-id.supabase.co
    SUPABASE_KEY=<your publishable / anon key>

Install once:
    pip install supabase python-dotenv
"""

import csv
import os
import re
import sys

from dotenv import load_dotenv
from supabase import create_client

COLUMNS = [
    "title", "price", "rating", "category", "upc", "in_stock",
    "stock_count", "product_url", "image_url", "description",
]
RATING_WORDS = {"zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5}


def get_client():
    load_dotenv()
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_KEY")
    if not url or not key:
        sys.exit("Missing SUPABASE_URL or SUPABASE_KEY. Add them to your .env file.")
    return create_client(url, key)


# ---------- cleaning helpers (make CSV text match the table's types) ----------

def to_number(value):
    """'£51.77' -> 51.77"""
    if value is None or str(value).strip() == "":
        return None
    cleaned = re.sub(r"[^0-9.]", "", str(value))
    return float(cleaned) if cleaned else None


def to_int(value):
    """'22', '22 available', 'Three', 3 -> int"""
    if value is None or str(value).strip() == "":
        return None
    text = str(value).strip().lower()
    if text in RATING_WORDS:
        return RATING_WORDS[text]
    digits = re.search(r"\d+", text)
    return int(digits.group()) if digits else None


def to_bool(value):
    """'True', 'In stock', 'yes', 1 -> True"""
    if isinstance(value, bool):
        return value
    text = str(value).strip().lower()
    return text in {"true", "1", "yes", "y"} or text.startswith("in stock")


def clean_row(book):
    return {
        "upc": str(book["upc"]).strip(),
        "title": str(book["title"]).strip(),
        "price": to_number(book.get("price")),
        "rating": to_int(book.get("rating")),
        "category": book.get("category") or None,
        "in_stock": to_bool(book.get("in_stock")),
        "stock_count": to_int(book.get("stock_count")),
        "product_url": book.get("product_url") or None,
        "image_url": book.get("image_url") or None,
        "description": book.get("description") or None,
    }


# ---------- main actions ----------

def test_connection():
    client = get_client()
    result = client.table("books").select("id", count="exact").limit(1).execute()
    print(f"Connected to Supabase. 'books' table currently has {result.count} rows.")


def save_to_supabase(books):
    """Insert or update books. Re-running is safe: rows are matched on upc."""
    rows = [clean_row(b) for b in books if b.get("upc")]
    if not rows:
        print("No books to upload.")
        return
    client = get_client()
    client.table("books").upsert(rows, on_conflict="upc").execute()
    print(f"Saved {len(rows)} books to Supabase.")


def load_csv(path="books.csv"):
    # utf-8-sig removes the invisible marker Excel/pandas sometimes put before the first column
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    # tidy column names: " Title " -> "title"
    rows = [{(k or "").strip().strip("﻿").lower(): v for k, v in r.items()} for r in rows]
    if rows and "title" not in rows[0]:
        sys.exit(f"Couldn't find a 'title' column. Columns in {path}: {list(rows[0].keys())}")
    return rows


if __name__ == "__main__":
    if "--test" in sys.argv:
        test_connection()
    else:
        save_to_supabase(load_csv())
        test_connection()
