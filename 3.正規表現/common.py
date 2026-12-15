import json
import re

def get_article(title):
    with open("jawiki-country.json", "r", encoding="utf-8") as f:
        for line in f:
            data = json.loads(line)

            if data["title"] == title:
                return data["text"]

    return None

def get_template(text):
    template = re.search(r"\{\{基礎情報 国(.*?)^\}\}", text, re.MULTILINE | re.DOTALL)

    result = re.findall(r"^\|([^=\n]+)=(.*?)(?=^\||\Z)", template.group(1), re.MULTILINE | re.DOTALL)

    data = {}

    for key, value in result:
        data[key.strip()] = value.strip()

    return data