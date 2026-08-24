import json
from urllib.request import urlopen

wordlist = "https://raw.githubusercontent.com/gadenbuie/garrickadenbuie-com/refs/heads/main/blog/wordle-guess-helper/wordle.json"

def load_words():
    with urlopen(wordlist) as response:
        data = json.load(response)

    answers = [word.lower() for word in data.get("answers", [])]

    #this is a stupid edge case and i hate it and it's all because of the word RUNNY (and probably more)
    backup_words = [word.lower() for word in data.get("words", []) if word.lower() not in answers]

    return answers, backup_words