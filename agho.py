import argparse
import string
import sys

from rich import print
from rich.markup import escape
from rich.panel import Panel

PUNCTUATION_TO_SPACE = str.maketrans({ch: " " for ch in string.punctuation})


def parse_args():
    parser = argparse.ArgumentParser(prog="agho", description="Custom Wordlist Generator")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--file", help="file to scrape")
    source.add_argument("--url", help="website url to scrape (not implemented yet)")
    parser.add_argument("--output", required=True, help="destination file for the output")
    parser.add_argument("--length", type=int, default=4,help="minimum length of words to include in the wordlist (default: 4)",)
    parser.add_argument("--no-numbers", action="store_true",help="drop words that consist only of digits",)
    return parser.parse_args()


def show_panel(args):
    source = f"URL: {args.url}" if args.url else f"File: {args.file}"
    panel = Panel(
        f"[green]Output file: {escape(args.output)}[/green]\n"
        f"[blue]{escape(source)}[/blue]\n"
        f"[red]Minimum word length: {args.length}[/red]",
        title="AGHO Custom Wordlist Generator",
    )
    print(panel)


def read_file(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def clean_text(text, min_length=4, drop_numbers=False):
    """Turn raw text into a sorted list of unique words."""
    lowercased = text.lower()
    spaced = lowercased.translate(PUNCTUATION_TO_SPACE)  # punctuation -> spaces
    words = spaced.split()
    words = [w for w in words if len(w) >= min_length]
    if drop_numbers:
        words = [w for w in words if not w.isdigit()]
    return sorted(set(words))


def save_wordlist(words, path):
    with open(path, "w", encoding="utf-8") as f:
        for word in words:
            f.write(word + "\n")


def main():
    args = parse_args()
    show_panel(args)

    if args.url:
        print("[red]URL scraping is not implemented yet.[/red]")
        sys.exit(1)

    try:
        text = read_file(args.file)
    except (OSError, UnicodeDecodeError) as e:
        print(f"[red]Could not read {escape(args.file)}: {escape(str(e))}[/red]")
        sys.exit(1)

    words = clean_text(text, args.length, args.no_numbers)

    try:
        save_wordlist(words, args.output)
    except OSError as e:
        print(f"[red]Could not write {escape(args.output)}: {escape(str(e))}[/red]")
        sys.exit(1)

    print(f"[cyan]Wrote {len(words)} words to {escape(args.output)}[/cyan]")


if __name__ == "__main__":
    main()