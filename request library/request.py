import requests

# get website source code
response=requests.get("https://www.facebook.com")
print(response)

# check website status code
print(response.status_code)