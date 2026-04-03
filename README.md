# Book Scraper

This project scrapes the full catalogue from `https://books.toscrape.com/` and saves each book's title, price, availability, and rating to a CSV file.

## Features
- Scrapes all 50 catalogue pages
- Collects 1000 books into one structured dataset
- Extracts title, price, availability, and star rating
- Saves results as UTF-8 CSV for spreadsheet-friendly use

## Project Structure
```text
project1_book_scraper/
  scraper.py
  README.md
  requirements.txt
  output/
    books.csv
```

## Install
```bash
pip install -r requirements.txt
```

## Run
Default output path:

```bash
python scraper.py
```

Custom output path:

```bash
python scraper.py --output output/my_books.csv
```

## Output
- `output/books.csv`: full catalogue dataset

## Skills Demonstrated
- Multi-page web scraping
- HTML parsing with BeautifulSoup
- Pagination discovery
- CSV export
- Basic error handling for unreliable page elements
