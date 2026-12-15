import re
import json
from common import get_article

text = get_article("イギリス")

for line in text.splitlines():
    result = re.search(r"\[\[Category:([^|\]]+)", line)
    if result:
        print(result.group(1))
        

#別解
import re

text = get_article("イギリス")

result = re.findall(r"\[\[Category:([^|\]]+)", text)

for name in result:
    print(name)