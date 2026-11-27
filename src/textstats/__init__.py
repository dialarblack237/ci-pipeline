"""textstats: tiny text statistics library used as the CI sample app."""

from .core import analyze, tokenize, top_words

__all__ = ["analyze", "top_words", "tokenize"]
__version__ = "1.0.0"
