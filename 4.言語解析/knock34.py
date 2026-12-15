import spacy
import ginza

text = """
メロスは激怒した。
必ず、かの邪智暴虐の王を除かなければならぬと決意した。
メロスには政治がわからぬ。
メロスは、村の牧人である。
笛を吹き、羊と遊んで暮して来た。
けれども邪悪に対しては、人一倍に敏感であった。
"""

nlp = spacy.load("ja_ginza")
doc = nlp(text.replace("\n", ""))

for token in doc:
    if token.text == "メロス" and token.dep_ == "nsubj":
        print(ginza.bunsetu_span(token.head).text.rstrip("。"))