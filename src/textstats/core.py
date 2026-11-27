"""Core text statistics functions."""

import re
from collections import Counter

_WORD = re.compile(r"[A-Za-z0-9']+")


def tokenize(text: str) -> list[str]:
    """Split text into lowercase words (letters, digits, apostrophes)."""
    return [w.lower() for w in _WORD.findall(text)]


def top_words(text: str, n: int = 3) -> list[tuple[str, int]]:
    """Return the n most common words; ties are broken alphabetically."""
    if n < 0:
        raise ValueError("n must be >= 0")
    counts = Counter(tokenize(text))
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:n]


def analyze(text: str) -> dict:
    """Return word, unique-word, sentence and character counts plus average word length."""
    words = tokenize(text)
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    avg = round(sum(len(w) for w in words) / len(words), 2) if words else 0.0
    return {
        "words": len(words),
        "unique_words": len(set(words)),
        "sentences": len(sentences),
        "characters": len(text),
        "avg_word_length": avg,
    }
