"""Estimate how long it takes to read a text file (or some pasted text)."""

import argparse
import math
import re
import sys


def count_words(text):
    return len(re.findall(r"[A-Za-z0-9']+", text))


def format_time(minutes):
    total_seconds = round(minutes * 60)
    mins, secs = divmod(total_seconds, 60)
    if mins == 0:
        return f"{secs} sec"
    if secs == 0:
        return f"{mins} min"
    return f"{mins} min {secs} sec"


def main():
    parser = argparse.ArgumentParser(description="Estimate reading time for some text.")
    parser.add_argument("file", nargs="?", help="text file to read (leave out to read from stdin)")
    parser.add_argument("--wpm", type=int, default=230, help="reading speed in words per minute (default 230)")
    args = parser.parse_args()

    if args.wpm <= 0:
        parser.error("--wpm has to be more than 0")

    if args.file:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    else:
        text = sys.stdin.read()

    words = count_words(text)
    sentences = max(1, len(re.findall(r"[.!?]+", text))) if words else 0
    minutes = words / args.wpm
    read_aloud = words / 150

    print(f"Words:            {words}")
    print(f"Sentences:        {sentences}")
    if sentences:
        print(f"Words/sentence:   {words / sentences:.1f}")
    print(f"Reading time:     {format_time(minutes)} (at {args.wpm} wpm)")
    print(f"Read out loud:    {format_time(read_aloud)} (at 150 wpm)")
    print(f"Rounded up:       {math.ceil(minutes) if words else 0} min read")


if __name__ == "__main__":
    main()
