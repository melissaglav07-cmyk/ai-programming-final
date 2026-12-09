# Books to Scrape

## Purpose
A small data pipeline that collects book data from [books.toscrape.com](https://books.toscrape.com/), stores it in a Supabase (PostgreSQL) database, and shows it in a web page called **Bookshelf**, where you can search, filter, sort and open the details of each book.

![Bookshelf screenshot](screenshot.png)

## Files
| File | What it does |
|------|--------------|
| `books_scraper.py` | First version: scrapes a small number of books (10 by default) and saves them to `books.csv` |
| `books_scraper_100.py` | **Final scraper**: adds 100 new books per run (or up to a total you choose), skips books already saved, appends to `books.csv` and uploads to Supabase |
| `upload_to_supabase.py` | Cleans the rows and uploads them to the Supabase `books` table; can also test the connection |
| `bookshelf.html` | The interface: reads the books from Supabase and displays them |
| `books.csv` | The scraped data (1,000 books, the whole site) |
| `books.json` | Early test output (5 books) |
| `env.example` | Template for the `.env` file with placeholder values |
| `requirements.txt` | The Python packages the project needs |
| `schema.sql` | SQL to create the Supabase `books` table and its access rules |

## Data collection
- **Source:** books.toscrape.com, a sandbox website built for scraping practice (50 catalogue pages, 20 books per page).
- **How:** Python with `requests` downloads each page and `BeautifulSoup` reads the HTML. The scraper walks the catalogue pages, then opens each book's own page to get the details.
- **Fields collected:** title, price, rating (1–5), category, UPC, in stock (yes/no), stock count, product URL, image URL and description.
- The scraper waits a short moment between requests to avoid overloading the site.

## Data persistence
- **`books.csv`**: a local copy of everything scraped. Each run of `books_scraper_100.py` adds new rows and keeps the old ones, so the data builds up over several runs.
- **Supabase table `books`**: the same columns, stored in a hosted PostgreSQL database so the web page can read them. Rows are upserted using the **UPC** as the unique key, so running the upload twice does not create duplicates.
- **Browser localStorage**: `bookshelf.html` remembers the Supabase URL and key you typed, only in your own browser, so you don't have to type them again.
- **Why:** the CSV is easy to check and works offline; the database makes the data available to the interface and is the kind of storage a real app would use.

## User interaction
1. Open `bookshelf.html` in a browser.
2. Enter your Supabase project URL and publishable/anon key, then connect.
3. Browse the books: search by title, filter by genre and minimum rating, and sort by rating, price or title.
4. Click a book to see its details (description, stock, link to the original page).

## Setup
**Requirements:** Python 3.9+, a free Supabase account.

1. Install the Python packages:
   ```bash
   pip install -r requirements.txt
   ```
2. In Supabase, create a project, open the **SQL Editor**, and run `schema.sql`. This creates the `books` table (with `upc` as a unique key) and the access rules the web page and upload script need.
3. Copy `env.example` to a new file called `.env` and fill in your own Supabase URL and key. **Never commit `.env`**; it is excluded by `.gitignore`.
4. Test the connection:
   ```bash
   python3 upload_to_supabase.py --test
   ```
5. Scrape and upload:
   ```bash
   python3 books_scraper_100.py          # adds 100 new books
   python3 books_scraper_100.py 1000     # keeps going until there are 1000 in total
   ```
   Or upload an existing `books.csv` with `python3 upload_to_supabase.py`.
6. Open `bookshelf.html` and connect with your URL and key.

## Learning
- **What I learned:** scraping, CSV files, Supabase and keeping keys in a `.env` file were all completely new to me. Before this project I had never learned about or even heard of these concepts. I now understand how data can move from a website, into a CSV file, into a database, and then into an interface someone can use.
- **Challenge:** Supabase's free plan pauses my project after a period of inactivity. When that happens, the Bookshelf page opens with no books, because it can't reach the database.
- **How I approached it:** I watch my email for Supabase's pause notification, and when it arrives I go to the Supabase dashboard, restore (unpause) the project and reload the page. This taught me that a project depending on an external hosted service can break for reasons outside my own code.

## Limitations and assistance
- The scraper depends on the current HTML of books.toscrape.com; if the site's structure changed, the selectors would need updating.
- `books_scraper.py` saves only to CSV; `books_scraper_100.py` is the version that also uploads to Supabase.
- Supabase's free plan pauses the project after a period of inactivity; while it is paused, the Bookshelf page shows no books until the project is restored in the Supabase dashboard.
- The table's access rules let anyone with the public (anon) key add or change rows, because the upload script uses that same key. This is acceptable for a class project; a real app would upload with a private server-side key or require users to log in.
- The web page needs the user to type in their own Supabase URL and key; there is no login system.
- **Assistance:** I built this project with help from Claude (Anthropic's AI assistant), which helped me write and debug the code. Libraries used: requests, BeautifulSoup, supabase-py and python-dotenv.
