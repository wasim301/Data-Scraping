import requests
from bs4 import BeautifulSoup
import csv
import json
from datetime import datetime

print("=" * 50)
print("  📚 Books Scraper - by wasim")
print("=" * 50)
print()

BASE_URL = "http://books.toscrape.com/"
all_books = []

print("🔍 Scraping books.toscrape.com ...")
print()

# Scrape first 3 pages
for page in range(1, 4):
    if page == 1:
        url = BASE_URL
    else:
        url = f"{BASE_URL}catalogue/page-{page}.html"

    response = requests.get(url)
    soup = BeautifulSoup(response.content, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:
        # Title
        title = book.find("h3").find("a")["title"]

        # Price
        price = book.find("p", class_="price_color").text.strip()

        # Rating
        rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
        rating_class = book.find("p", class_="star-rating")["class"][1]
        rating = rating_map.get(rating_class, 0)

        # Availability
        availability = book.find("p", class_="instock availability").text.strip()

        all_books.append({
            "title": title,
            "price": price,
            "rating": f"{rating}/5 ⭐",
            "availability": availability
        })

    print(f"✅ Page {page} done — {len(books)} books scraped")

print()
print(f"📊 Total books scraped: {len(all_books)}")
print()

# Save to CSV
with open("books_data.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["title", "price", "rating", "availability"])
    writer.writeheader()
    writer.writerows(all_books)

# Save to JSON
with open("books_data.json", "w", encoding="utf-8") as f:
    json.dump(all_books, f, indent=2, ensure_ascii=False)

print("💾 Data saved to:")
print("   → books_data.csv")
print("   → books_data.json")
print()

# Show top 5 books
print("🏆 Top 5 Highest Rated Books:")
print("-" * 50)
top_books = sorted(all_books, key=lambda x: x["rating"], reverse=True)[:5]
for i, book in enumerate(top_books, 1):
    print(f"{i}. {book['title'][:45]}...")
    print(f"   Price: {book['price']} | Rating: {book['rating']}")
    print()

print("=" * 50)
print("  ✅ Scraping Complete!")
print("=" * 50)
