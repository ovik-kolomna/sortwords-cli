'''Command line interface for sortwords.'''

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .core import read_words, sort_words


def build_parser() -> argparse.ArgumentParser:
    '''Build the argument parser.'''
    parser = argparse.ArgumentParser(
        prog='sortwords',
        description='Sort words by length, then alphabetically.',
    )
    parser.add_argument('path', type=Path, help='UTF-8 text file with words')
    parser.add_argument(
        '-r',
        '--reverse',
        action='store_true',
        help='longest first; reverse alphabetical within a length',
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    '''Run the sorter and return a process exit code.'''
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        words = read_words(args.path)
    except OSError as exc:
        print(f'sortwords: {exc}', file=sys.stderr)
        return 2
    for word in sort_words(words, reverse=args.reverse):
        print(word)
    return 0
