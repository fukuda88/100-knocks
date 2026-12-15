import spacy
from spacy import displacy

text = "メロスは激怒した。"

nlp = spacy.load("ja_ginza")
doc = nlp(text)

displacy.serve(doc, style="dep")