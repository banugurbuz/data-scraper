import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.content, "html.parser")

books = soup.select("article.product_pod")

book_data_list = []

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
    
print(book_data_list)
