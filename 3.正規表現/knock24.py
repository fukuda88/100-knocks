import re
from common import get_article

text = get_article("イギリス")

result = re.findall(r"\[\[ファイル:([^|\]]+)", text)

for name in result:
    print(name)