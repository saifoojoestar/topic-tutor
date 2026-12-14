#!/usr/bin/env python3
"""Convert Q/A flashcards in markdown/text to a CSV importable by Anki or Quizlet.

Accepted input formats (can be mixed):
    Q: question | A: answer            (one card per line)
    Q: question                        (block form; A: may span several lines
    A: answer                           until the next Q: or a blank line)

Usage:
    python3 flashcards_to_csv.py cards.md -o cards.csv          # Anki (comma CSV)
    python3 flashcards_to_csv.py cards.md -o cards.txt --quizlet  # Quizlet (tab)
"""
import argparse
import csv
import re
import sys

INLINE = re.compile(r"^\s*(?:[-*]\s*)?Q:\s*(.+?)\s*\|\s*A:\s*(.+?)\s*$", re.I)
Q_LINE = re.compile(r"^\s*(?:[-*]\s*)?Q:\s*(.*)$", re.I)
A_LINE = re.compile(r"^\s*A:\s*(.*)$", re.I)


def parse(text):
    cards, q, a, field = [], None, [], None

    def flush():
        nonlocal q, a, field
        if q and a:
            cards.append((q.strip(), " ".join(x.strip() for x in a).strip()))
        q, a, field = None, [], None

    for line in text.splitlines():
        m = INLINE.match(line)
        if m:
            flush()
            cards.append((m.group(1), m.group(2)))
            continue
        m = Q_LINE.match(line)
        if m:
            flush()
            q, field = m.group(1), "q"
            continue
        m = A_LINE.match(line)
        if m and q is not None:
            a, field = [m.group(1)], "a"
            continue
        if not line.strip():
            if field == "a":
                flush()
            continue
        if field == "q":
            q += " " + line.strip()
        elif field == "a":
            a.append(line)
    flush()
    return cards


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("input", help="markdown/text file with Q:/A: cards ('-' for stdin)")
    p.add_argument("-o", "--output", help="output file (default: stdout)")
    p.add_argument("--quizlet", action="store_true", help="tab-separated output for Quizlet")
    args = p.parse_args()

    text = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    cards = parse(text)
    if not cards:
        sys.exit("No cards found. Use 'Q: ... | A: ...' or Q:/A: line pairs.")

    out = open(args.output, "w", encoding="utf-8", newline="") if args.output else sys.stdout
    writer = csv.writer(out, delimiter="\t" if args.quizlet else ",")
    writer.writerows(cards)
    if args.output:
        out.close()
        print(f"Wrote {len(cards)} cards to {args.output}", file=sys.stderr)


if __name__ == "__main__":
    main()
