from main import add_word, count_words, split_words


def test_split_words():
    assert split_words("cat dog bird") == ["cat", "dog", "bird"]


def test_count_words():
    assert count_words(["cat", "dog", "cat"]) == {
        "cat": 2,
        "dog": 1,
    }


def test_add_word():
    freq = {}
    add_word(freq, "cat")
    add_word(freq, "cat")
    assert freq == {"cat": 2}


def test_long_words():
    words = ["cat", "elephant", "dog", "apple"]
    long_words = [word for word in words if len(word) > 4]
    assert long_words == ["elephant", "apple"]
