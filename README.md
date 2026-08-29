# sortwords-cli

Sort words by length, then alphabetically. Duplicate keys keep input order.

## Quick start

```sh
python -m sortwords words.txt
```

Input `words.txt`:

```
pear
fig
apple
kiwi
fig
```

Output:

```
fig
fig
kiwi
pear
apple
```

Reverse mode:

```sh
python -m sortwords words.txt --reverse
```

```
apple
pear
kiwi
fig
fig
```

## How it works

The sorter tokenizes the file on whitespace. Each token gets the key
`(len(word), word)`. Python's stable sort keeps equal keys in file order.
Reverse mode flips the key order, not the stable tie order.

## Options

| Flag | Meaning |
| --- | --- |
| `--reverse`, `-r` | Longest words first; reverse alphabetical within a length |
| `--help` | Show usage |

Exit codes: `0` on success, `2` when the input file cannot be read.

## Output format

One word per line. Blank lines in the input produce no output.

## Project layout

```
sortwords/
  core.py      sorting and tokenizing
  cli.py       argparse entry point
tests/
  test_sortwords.py
```

## Development & Tests

```sh
python -m unittest discover -s tests
```

No dependencies beyond the Python standard library.

## Limitations & License

Words are compared case-sensitively. The input is decoded as UTF-8.
Released under the MIT license; see `LICENSE`.
