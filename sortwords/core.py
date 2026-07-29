'''Core sorting helpers for sortwords.'''

from __future__ import annotations

from collections.abc import Iterable
from pathlib import Path


def tokenize(text: str) -> list[str]:
    '''Split text on arbitrary whitespace.'''
    return text.split()


def sort_words(words: Iterable[str], reverse: bool = False) -> list[str]:
    '''Return words ordered by length, then alphabetically.

    Python's sort is stable, so words with identical keys keep their input
    order. Reverse mode flips the key ordering without shuffling equal keys.
    '''
    return sorted(words, key=lambda word: (len(word), word), reverse=reverse)


def sort_text(text: str, reverse: bool = False) -> list[str]:
    '''Tokenize text and return the sorted words.'''
    return sort_words(tokenize(text), reverse=reverse)


def read_words(path: Path) -> list[str]:
    '''Read a UTF-8 file and tokenize its contents.'''
    return tokenize(path.read_text(encoding='utf-8'))
