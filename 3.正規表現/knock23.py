import re
from common import get_article

text = get_article("イギリス")

result = re.findall(r"^(={2,})([^=]+)={2,}$", text, re.MULTILINE)

for marks, name in result:
    level = len(marks) - 1
    print(name.strip(), level)