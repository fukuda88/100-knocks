import json
import re
import spacy
import matplotlib.pyplot as plt
from collections import Counter

nlp = spacy.load("ja_ginza")
counter = Counter()

with open("jawiki-country.json", "r", encoding="utf-8") as f:
    for line in f:
        data = json.loads(line)
        text = data["text"]

        # 強調マークアップの除去
        text = re.sub(r"'{2,5}", "", text)
        # ファイル参照の除去
        text = re.sub(r"\[\[ファイル:[^\]]+\]\]", "", text)
        # カテゴリの除去
        text = re.sub(r"\[\[Category:[^\]]+\]\]", "", text)
        # 内部リンクの除去
        text = re.sub(r"\[\[[^|\]]+\|([^\]]+)\]\]", r"\1", text)
        text = re.sub(r"\[\[([^\]]+)\]\]", r"\1", text)
        # 参照・脚注の除去
        text = re.sub(r"<ref[^>]*/>", "", text)
        text = re.sub(r"<ref[^>]*>.*?</ref>", "", text, flags=re.DOTALL)
        # 言語テンプレートの除去
        text = re.sub(r"\{\{lang\|[^|]+\|([^{}]+)\}\}", r"\1", text)
        # 外部リンクの除去
        text = re.sub(r"\[https?://[^\s\]]+\s+([^\]]+)\]", r"\1", text)
        # 残りのテンプレートの除去
        while re.search(r"\{\{[^{}]*\}\}", text):
            text = re.sub(r"\{\{[^{}]*\}\}", "", text)
        # HTMLタグの除去
        text = re.sub(r"<[^>]+>", "", text)
        # セクションのマークアップの除去
        text = re.sub(r"^=+|=+$", "", text, flags=re.MULTILINE)
        # 表の除去
        text = re.sub(r"\{\|.*?\|\}", "", text, flags=re.DOTALL)

        for paragraph in text.splitlines():
            doc = nlp.tokenizer(paragraph)

            for token in doc:
                if not token.is_space:
                    counter[token.text] += 1

frequencies = []

for word, count in counter.most_common():
    frequencies.append(count)

ranks = range(1, len(frequencies) + 1)

plt.loglog(ranks, frequencies)
plt.xlabel("Rank")
plt.ylabel("Frequency")
plt.title("Zipf's law")
plt.savefig("output/39.png")
plt.show()