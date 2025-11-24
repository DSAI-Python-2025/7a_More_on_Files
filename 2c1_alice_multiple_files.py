from pathlib import Path

def load_stop_words():
    path = Path("stopwords-en.txt")
    try:
        contents = path.read_text()
    except FileNotFoundError:
        print(f"Sorry, the file {path} does not exist.")
        return None
    else:
        stop_words = contents
    return stop_words

def word_frequency(text):
    words = text.split()
    num_words = len(words)
    frequency = {}
    word_value = None
    word_frequency_count = 0
    stop_words = load_stop_words()
    for i, word in enumerate(words):
        test_word = word.strip().lower()
        if test_word in stop_words:
            del words[i]
            continue

        if test_word not in frequency:
            frequency[test_word] = 0

        frequency[test_word] += 1

        if frequency[test_word] > word_frequency_count:
            word_value = test_word
            word_frequency_count = frequency[test_word]

    return num_words, word_value, word_frequency_count

def load_text(file_name):
    path = Path(file_name)
    try:
        contents = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"Sorry, the file {path} does not exist.")
        return None
    else:
        return contents

filenames = ['alice_in_wonderland.txt', 'siddhartha.txt', 'moby_dick.txt',
        'little_women.txt']
for filename in filenames:
    contents = load_text(filename)
    if not contents:
        continue

    number_words, most_frequent_word, frequency_count = word_frequency(contents)
    print(f"The file {filename} has about {number_words} words.")
    print(f"Word '{most_frequent_word}' appears {frequency_count} time in {filename}")
