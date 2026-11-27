import pytest

from textstats import analyze, tokenize, top_words


def test_tokenize_lowercases_and_strips_punctuation():
    assert tokenize("Hello, World! It's 2026.") == ["hello", "world", "it's", "2026"]


def test_tokenize_empty():
    assert tokenize("") == []


def test_top_words_orders_by_count_then_alpha():
    assert top_words("b a b a c", 2) == [("a", 2), ("b", 2)]


def test_top_words_zero_and_negative():
    assert top_words("a b", 0) == []
    with pytest.raises(ValueError):
        top_words("a", -1)


def test_analyze_counts():
    r = analyze("One two. Two three!")
    assert r["words"] == 4
    assert r["unique_words"] == 3
    assert r["sentences"] == 2
    assert r["avg_word_length"] == 3.5


def test_analyze_empty_text():
    assert analyze("") == {
        "words": 0,
        "unique_words": 0,
        "sentences": 0,
        "characters": 0,
        "avg_word_length": 0.0,
    }
