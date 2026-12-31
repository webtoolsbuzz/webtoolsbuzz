#!/usr/bin/env python3
"""Count words, characters, sentences and reading time in text files.

Usage:
  python word_count.py essay.txt notes.md
  some-command | python word_count.py -
"""
import argparse
import re
import sys

# A word is anything between spaces or long dashes with a letter or digit in it.
WORD = re.compile(r"[^\s—–]*\w[^\s—–]*")
SENTENCE = re.compile(r"[.!?]+(?=[\"'”’)\]]*(?:\s|$))")


def count(text):
    words = len(WORD.findall(text))
    sentences = len(SENTENCE.findall(text))
    return {
        "words": words,
        "characters": len(text),
        "characters without spaces": len(re.sub(r"\s", "", text)),
        "sentences": max(sentences, 1) if words else 0,
        "paragraphs": len([p for p in re.split(r"\n\s*\n", text) if p.strip()]),
    }


def duration(words, per_minute):
    minutes, seconds = divmod(round(words * 60 / per_minute), 60)
    return f"{minutes} min {seconds:02d} s"


def positive(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be 1 or more")
    return number


def main():
    parser = argparse.ArgumentParser(description="Count words and reading time.")
    parser.add_argument("files", nargs="+", help="text files, or - for standard input")
    parser.add_argument("--read", type=positive, default=238, help="reading speed, words per minute (default 238)")
    parser.add_argument("--speak", type=positive, default=150, help="speaking speed, words per minute (default 150)")
    args = parser.parse_args()

    for name in args.files:
        try:
            if name == "-":
                text = sys.stdin.buffer.read().decode("utf-8-sig")
            else:
                with open(name, encoding="utf-8-sig") as file:
                    text = file.read()
        except (OSError, UnicodeDecodeError) as error:
            sys.exit(f"Can't read {name}: {error}")
        result = count(text)
        print(name)
        for label, value in result.items():
            print(f"  {label:<26}{value:,}")
        print(f"  {'reading time':<26}{duration(result['words'], args.read)}")
        print(f"  {'speaking time':<26}{duration(result['words'], args.speak)}")


if __name__ == "__main__":
    main()
