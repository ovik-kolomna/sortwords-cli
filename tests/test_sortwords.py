import io
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from sortwords.cli import build_parser, main
from sortwords.core import read_words, sort_text, sort_words, tokenize


class TokenizeTests(unittest.TestCase):
    def test_splits_on_whitespace(self):
        self.assertEqual(tokenize('alpha  beta\n gamma\t'), ['alpha', 'beta', 'gamma'])

    def test_empty_text_has_no_words(self):
        self.assertEqual(tokenize(' \n\t '), [])


class SortWordsTests(unittest.TestCase):
    def test_sorts_by_length_then_alphabetically(self):
        words = ['pear', 'fig', 'apple', 'kiwi']
        self.assertEqual(sort_words(words), ['fig', 'kiwi', 'pear', 'apple'])

    def test_reverse_uses_reverse_key_order(self):
        words = ['pear', 'fig', 'apple', 'kiwi']
        self.assertEqual(sort_words(words, reverse=True), ['apple', 'pear', 'kiwi', 'fig'])

    def test_duplicate_keys_keep_input_order(self):
        words = ['fig', 'fig', 'kiwi']
        self.assertEqual(sort_words(words), ['fig', 'fig', 'kiwi'])

    def test_reverse_keeps_duplicate_input_order(self):
        words = ['fig', 'fig', 'kiwi']
        self.assertEqual(sort_words(words, reverse=True), ['kiwi', 'fig', 'fig'])

    def test_sort_text_reads_tokens(self):
        self.assertEqual(sort_text('bbb a cc'), ['a', 'cc', 'bbb'])


class ReadWordsTests(unittest.TestCase):
    def test_reads_utf8_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'words.txt'
            path.write_text('café\nnaïve\n', encoding='utf-8')
            self.assertEqual(read_words(path), ['café', 'naïve'])


class CliTests(unittest.TestCase):
    def test_main_prints_sorted_words(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'words.txt'
            path.write_text('pear\nfig\napple\n', encoding='utf-8')
            output = io.StringIO()
            with redirect_stdout(output):
                code = main([str(path)])
        self.assertEqual(code, 0)
        self.assertEqual(output.getvalue().splitlines(), ['fig', 'pear', 'apple'])

    def test_main_supports_reverse(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'words.txt'
            path.write_text('pear\nfig\napple\n', encoding='utf-8')
            output = io.StringIO()
            with redirect_stdout(output):
                code = main([str(path), '--reverse'])
        self.assertEqual(code, 0)
        self.assertEqual(output.getvalue().splitlines(), ['apple', 'pear', 'fig'])

    def test_parser_defaults_to_forward_sort(self):
        args = build_parser().parse_args(['words.txt'])
        self.assertFalse(args.reverse)

    def test_missing_file_reports_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / 'missing.txt'
            error = io.StringIO()
            with redirect_stderr(error):
                code = main([str(missing)])
        self.assertEqual(code, 2)
        self.assertIn('sortwords:', error.getvalue())
