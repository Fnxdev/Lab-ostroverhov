from generator import get_lines, get_long_words, get_frequent_words, get_top_words
import pytest


def test_get_lines():
    text = "cat,\ndog"
    lines = get_lines(text)
    assert lines == ["cat,", "dog"]


@pytest.mark.parametrize(
    "text, n, expected",
    [
        ("cat elephant dog", 3, ["elephant"]),
        ("cat dog mouse", 3, ["mouse"]),
        ("cat dog", 5, []),
    ],
)
def test_get_long_words(text, n, expected):
    assert get_long_words(text, n) == expected


@pytest.mark.parametrize(
    "text, k, expected",
    [
        ("cat cat cat dog dog bird", 1, ["cat", "dog"]),
        ("cat cat dog", 2, []),
        ("cat dog bird", 1, []),
        ("", 1, []),
    ],
)
def test_get_frequent_words(text, k, expected):
    assert get_frequent_words(text, k) == expected


@pytest.mark.parametrize(
    "text, n, expected",
    [
        ("cat dog cat cat dog", 2, [("cat", 3), ("dog", 2)]),
        ("cat cat dog", 1, [("cat", 2)]),
        ("", 2, []),
    ],
)
def test_get_top_words(text, n, expected):
    assert get_top_words(text, n) == expected
