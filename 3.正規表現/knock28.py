import re
from common import get_article

text = get_article("イギリス")

template = re.search(r"\{\{基礎情報 国(.*?)^\}\}", text, re.MULTILINE | re.DOTALL)

result = re.findall(r"^\|([^=\n]+)=(.*?)(?=^\||\Z)", template.group(1), re.MULTILINE | re.DOTALL)

data = {}

for key, value in result:
    # 問題26：強調マークアップの除去
    value = re.sub(r"'{2,5}", "", value)
    # 問題28：ファイル参照の除去
    value = re.sub(r"\[\[ファイル:[^\]]+\]\]", "", value)
    # 問題27：内部リンクの除去
    value = re.sub(r"\[\[[^|\]]+\|([^\]]+)\]\]", r"\1", value)
    value = re.sub(r"\[\[([^\]]+)\]\]", r"\1", value)
    # 問題28：参照・脚注の除去
    value = re.sub(r"<ref[^>]*>.*?</ref>", "", value, flags=re.DOTALL)
    value = re.sub(r"<ref[^>]*/>", "", value)
    # 問題28：言語テンプレートの除去
    value = re.sub(r"\{\{lang\|[^|]+\|([^{}]+)\}\}", r"\1", value)
    # 問題28：外部リンクの除去
    value = re.sub(r"\[https?://[^\s\]]+\s+([^\]]+)\]", r"\1", value)
    # 問題28：残りのテンプレートの除去
    value = re.sub(r"\{\{[^{}]*\}\}", "", value)
    # 問題28：HTMLタグの除去
    value = re.sub(r"<[^>]+>", "", value)

    data[key.strip()] = value.strip()

for key, value in data.items():
    print(key, ":", value)