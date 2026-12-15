import json
import re
import spacy
import math
from collections import Counter

nlp = spacy.load("ja_ginza")

df_counter = Counter()
japan_counter = Counter()
N = 0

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

        N += 1
        article_counter = Counter()

        for paragraph in text.splitlines():
            doc = nlp.tokenizer(paragraph)

            for token in doc:
                if token.tag_.startswith("名詞"):
                    article_counter[token.text] += 1

        for word in article_counter:
            df_counter[word] += 1

        if data["title"] == "日本":
            japan_counter = article_counter

result = []

for word, tf in japan_counter.items():
    idf = math.log(N / df_counter[word])
    tfidf = tf * idf

    result.append((word, tf, idf, tfidf))

result.sort(key=lambda x: x[3], reverse=True)

print("単語", "TF", "IDF", "TF-IDF", sep="\t")

for word, tf, idf, tfidf in result[:20]:
    print(word, tf, f"{idf:.4f}", f"{tfidf:.4f}", sep="\t")