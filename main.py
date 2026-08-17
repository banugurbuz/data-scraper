import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.content, "html.parser")

books = soup.select("article.product_pod")

for book in books:
    title = book.select_one("h3 a")["title"]
    price = book.select_one("p.price_color").text
    availability = book.select_one("p.instock.availability").get_text(strip=True)

    rating_element = book.select_one("p.star-rating")
    rating = rating_element["class"][1]
    
    print(title, price, availability, rating)
