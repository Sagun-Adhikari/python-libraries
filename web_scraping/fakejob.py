import requests
from bs4 import  BeautifulSoup

url="https://realpython.github.io/fake-jobs/"
response=requests.get(url)

soup=BeautifulSoup(response.text,"html.parser")
# print(soup.title)
# cards=soup.find_all("div",class_="card")
# print("no of cars is :",len(cards))

# jobtitle=soup.find_all("h2",class_="title is-5")
# for jt in jobtitle:
#     print(jt.text)

# companyname=soup.find_all("h3",class_="subtitle is-6 company")
# for cn in companyname:
#         print(cn.text)

jobs = soup.find_all("div", class_="card-content")

for job in jobs:
    title = job.find("h2", class_="title is-5").text.strip()
    company = job.find("h3", class_="subtitle is-6 company").text.strip()
    location = job.find("p", class_="location").text.strip()
    date = job.find("time").text.strip()

    print("Job Title :", title)
    print("Company   :", company)
    print("Location  :", location)
    print("Date      :", date)
    print("-" * 40)