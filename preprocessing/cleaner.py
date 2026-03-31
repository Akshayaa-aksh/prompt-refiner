import re

def preprocess(text):
    text = text.lower()

    # 🔥 normalize slang
    slang_map = {
        "hru": "how are you",
        "hwru": "how are you",
        "broo": "bro",
        "hii": "hi"
    }

    for slang, proper in slang_map.items():
        text = text.replace(slang, proper)

    # remove filler words
    filler_words = ["bro", "pls", "please", "hey", "hi", "hello", "idk"]
    pattern = r'\b(' + '|'.join(filler_words) + r')\b'
    text = re.sub(pattern, '', text)

    # remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()

    return text