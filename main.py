import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

first_book = soup.select_one("article.product_pod h3 a")

print(first_book["title"])

