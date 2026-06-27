import requests
from bs4 import BeautifulSoup
for page in range(1,6):
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"
    response=requests.get(url)
    soup=BeautifulSoup(response.text,"html.parser")
    # print("title of page",page)
    # print(soup.title.text)
# count no of books across thesite
    countpage=soup.find_all("h3")
    print(len(countpage))