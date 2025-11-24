from pathlib import Path

def word_frequency(text):
    words = text.split()
    frequency = {}
    word_value = None
    word_frequency_count = 0
    for word in words:
        test_word = word.strip().lower()

        if test_word not in frequency:
            frequency[test_word] = 0

        frequency[test_word] += 1

        if frequency[test_word] > word_frequency_count:
            word_value = test_word
            word_frequency_count = frequency[test_word]

    num_words = len(words)
    return num_words, word_value, word_frequency_count


def load_text(file_name):
    path = Path(file_name)
    try:
        contents = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"Sorry, the file {path} does not exist.")
    else:
        return contents


contents = load_text("alice_in_wonderland.txt")
number_words, most_frequent_word, frequency_count = word_frequency(contents)
print(f"The file has about {number_words} words.")
print(f"Word '{most_frequent_word}' appears {frequency_count} times.")
