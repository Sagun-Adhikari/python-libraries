from bs4 import BeautifulSoup
import pandas as pd
import requests

url="https://quotes.toscrape.com/"
response= requests.get(url)
soup=BeautifulSoup(response.text,"html.parser")
print(soup.title.text)
quotes = soup.find_all("small", class_="author")
for q in quotes:
    print(q.text)

