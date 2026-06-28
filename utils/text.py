import re

def tokenize(text):
    return re.findall(r"\w+|[^\w\s]", text)

def clean_text(text):
    return re.sub(r"\s+([,.!?;:])", r"\1", text)