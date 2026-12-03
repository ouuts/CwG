# AGHO

A custom wordlist generator. It reads text, cleans it, and writes a sorted,
de-duplicated wordlist (one word per line).

> **Status:** early work in progress. Only `--file` input works; `--url`
> scraping is not implemented yet.

## Install

```bash
pip install -r requirements.txt
```

## Usage

```bash
python agho.py --file examples/webtest.txt --output wordlist.txt
python agho.py --file notes.txt --output wordlist.txt --length 6 --no-numbers
```

| Option | Description |
|---|---|
| `--file` | Text file to read (mutually exclusive with `--url`) |
| `--url` | Website to scrape (not implemented yet) |
| `--output` | Destination file (required) |
| `--length` | Minimum word length (default: 4) |
| `--no-numbers` | Drop words made only of digits |

## How words are extracted

Text is lowercased, punctuation is replaced with spaces, and the result is split
on whitespace. So `admin@example.com` becomes `admin`, `example`, `com`, and
`Cyber-Security` becomes `cyber`, `security`.

## Roadmap

- [ ] URL scraping
- [ ] Option to keep emails / hyphenated words intact
- [ ] Tests

## License

TBD
