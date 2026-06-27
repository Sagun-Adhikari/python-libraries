import requests
from bs4 import BeautifulSoup
import csv
from urllib.parse import urljoin

main_url = "https://books.toscrape.com/"

response = requests.get(main_url)
soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

data = []

for book in books:
    relative_link = book.find("a")["href"]
    book_url = urljoin(main_url, relative_link)

    res = requests.get(book_url)
    book_soup = BeautifulSoup(res.text, "html.parser")

    # safety check (VERY IMPORTANT)
    price_tag = book_soup.find("p", class_="price_color")

    if price_tag is None:
        print("Skipping broken page:", book_url)
        continue

    title = book_soup.find("h1").text
    price = price_tag.text
    availability = book_soup.find("p", class_="instock availability").text.strip()

    data.append([title, price, availability])

# save CSV
with open("books.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Title", "Price", "Availability"])
    writer.writerows(data)

print("Done")