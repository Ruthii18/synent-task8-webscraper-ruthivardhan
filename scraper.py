import requests
from bs4 import BeautifulSoup
import csv

BASE_URL = "https://books.toscrape.com/catalogue/"
START_URL = "https://books.toscrape.com/catalogue/page-1.html"

def get_soup(url):
    response = requests.get(url)
    return BeautifulSoup(response.text, "html.parser")


def scrape_books(soup):
    books = []
    articles = soup.find_all("article", class_="product_pod")
    
    for article in articles:
        title = article.h3.a["title"]
        price = article.find("p", class_="price_color").text.strip()
        rating = article.p["class"][1]
        
        books.append({
            "title": title,
            "price": price,
            "rating": rating
        })
    
    return books

def get_next_page(soup):
    next_btn = soup.find("li", class_="next")
    if next_btn:
        next_page = next_btn.a["href"]
        return BASE_URL + next_page
    return None

def save_to_csv(books):
    with open("books.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["title", "price", "rating"])
        writer.writeheader()
        writer.writerows(books)
    print(f"Saved {len(books)} books to books.csv!")


def main():
    all_books = []
    url = START_URL
    page = 1

    while url:
        print(f"Scraping page {page}...")
        soup = get_soup(url)
        books = scrape_books(soup)
        all_books.extend(books)
        url = get_next_page(soup)
        page += 1

    save_to_csv(all_books)
    print(f"Done! Total books scraped: {len(all_books)}")

if __name__ == "__main__":
    main()