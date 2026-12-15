import requests
from common import get_article, get_template

text = get_article("イギリス")
data = get_template(text)

filename = data["国旗画像"]

url = "https://ja.wikipedia.org/w/api.php"

params = {
    "action": "query",
    "titles": "File:" + filename,
    "prop": "imageinfo",
    "iiprop": "url",
    "format": "json",
    "formatversion": "2"
}

headers = {
    "User-Agent": "NLP100Knock/1.0"
}

response = requests.get(url, params=params, headers=headers)
response.raise_for_status()

result = response.json()

print(result["query"]["pages"][0]["imageinfo"][0]["url"])