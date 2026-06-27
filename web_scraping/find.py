html= """
<html>
<body>
    <h1 class="title">Hello World</h1>
    <p class="desc">Python scraping is fun</p>
</body>
</html>
"""
import requests
from bs4 import BeautifulSoup

url = "https://example.com"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

soup = BeautifulSoup(html, "html.parser")

print(soup.find("h1").text)
print(soup.find("p").text)