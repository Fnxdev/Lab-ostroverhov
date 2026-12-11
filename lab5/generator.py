

def get_lines(text):
    lines = [line for line in text.split("\n")]
    return lines


def get_long_words(text, n):
    words = [word for word in text.split() if len(word) > n]
    return words


def get_frequent_words(text, k):
    words = text.split()
    repeats = [word for word in words if words.count(word) > k]
    return list(dict.fromkeys(repeats))


def get_top_words(text, n):
    words = text.split()
    unique = set(words)
    top = sorted(unique, key=words.count, reverse=True)
    return [(word, words.count(word)) for word in top[:n]]