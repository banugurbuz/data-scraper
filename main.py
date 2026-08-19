import csv
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://books.toscrape.com/catalogue/page-1.html"

book_data_list = []

while url:

    response = requests.get(url)

    soup = BeautifulSoup(response.content, "html.parser")

    books = soup.select("article.product_pod")

    for book in books:
        title = book.select_one("h3 a")["title"]
        price = book.select_one("p.price_color").text
        availability = book.select_one("p.instock.availability").get_text(strip=True)

        rating_element = book.select_one("p.star-rating")
        rating = rating_element["class"][1]

        book_data = {
            "title": title,
            "price": price,
            "availability": availability,
            "rating": rating
        }

        book_data_list.append(book_data)

    next_link = soup.select_one("li.next a")

    if next_link:
        url = urljoin(url, next_link["href"])
    else:
        url = None
    
with open("books.csv", "w", newline="", encoding="utf-8") as file:
    fieldnames = ["title", "price", "availability", "rating"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(book_data_list)

print(f"Saved {len(book_data_list)} books to books.csv")
