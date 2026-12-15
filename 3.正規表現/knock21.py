import re
import json
from common import get_article

text = get_article("イギリス")

for line in text.splitlines():
    if re.search(r"\[\[Category:.*\]\]$", line):
        print(line)