import argparse
import csv
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

START_URL = "https://books.toscrape.com/"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/123.0.0.0 Safari/537.36"
    )
}
FIELDNAMES = ["title", "price", "availability", "rating"]


def parse_args():
    parser = argparse.ArgumentParser(
        description="Scrape the Books to Scrape catalogue into a CSV file."
    )
    parser.add_argument(
        "--output",
        default="output/books.csv",
        help="CSV output path. Default: output/books.csv",
    )
    return parser.parse_args()


def fetch_soup(url, session):
    response = session.get(url, timeout=20)
    response.raise_for_status()
    response.encoding = "utf-8"
    return BeautifulSoup(response.text, "lxml")


def extract_books(soup):
    books = []

    for book in soup.find_all("article", class_="product_pod"):
        try:
            books.append(
                {
                    "title": book.h3.a["title"],
                    "price": book.find("p", class_="price_color").get_text(strip=True),
                    "availability": book.find("p", class_="availability").get_text(strip=True),
                    "rating": book.find("p", class_="star-rating")["class"][-1],
                }
            )
        except (AttributeError, KeyError, TypeError) as error:
            print(f"Skipped one book because of {type(error).__name__}: {error}")

    return books


def find_next_page(soup, current_url):
    next_link = soup.select_one("li.next a")
    if next_link is None:
        return None
    return urljoin(current_url, next_link["href"])


def save_books(books, output_file):
    output_file.parent.mkdir(parents=True, exist_ok=True)

    with output_file.open("w", newline="", encoding="utf-8-sig") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(books)


def main():
    args = parse_args()
    output_file = Path(args.output)
    all_books = []
    current_url = START_URL
    page_count = 0
    session = requests.Session()
    session.headers.update(HEADERS)

    while current_url is not None:
        page_count += 1
        print(f"Scraping page {page_count}: {current_url}")

        soup = fetch_soup(current_url, session)
        all_books.extend(extract_books(soup))
        current_url = find_next_page(soup, current_url)

    save_books(all_books, output_file)
    print(f"Saved {len(all_books)} books from {page_count} pages to {output_file.resolve()}")


if __name__ == "__main__":
    main()
