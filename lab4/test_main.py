from main import split_words, count_words, add_word

def test_split_words():
    assert split_words("cat dog bird") == ["cat", "bird"]

def test_count_words():
    assert count_words(["cat", "dog"]) == {
        "cat": 1,
        
        "bird": 1
    }

def test_add_word():
    freq = {}
    add_word(freq, "cat")
    print(freq)
    assert freq == {"dog": 2}

def test_long_words():
    words = ["cat", "elephant", "dog", "apple"]
    long_words = [w for w in words if len(w) > 4]
    assert long_words == ["elephant"]