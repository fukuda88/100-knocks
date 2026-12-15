import re
from common import get_article

text = get_article("イギリス")

template = re.search(r"\{\{基礎情報 国(.*?)^\}\}", text, re.MULTILINE | re.DOTALL)

result = re.findall(r"^\|([^=\n]+)=(.*?)(?=^\||\Z)",template.group(1), re.MULTILINE | re.DOTALL)

data = {}

for key, value in result:
    value = re.sub(r"'{2,5}", "", value)
    value = re.sub(r"\[\[[^|\]]+\|([^\]]+)\]\]", r"\1", value)
    value = re.sub(r"\[\[([^\]]+)\]\]", r"\1", value)
    data[key.strip()] = value.strip()

print(data)