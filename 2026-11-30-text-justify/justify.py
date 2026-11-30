import sys
import argparse


def justify(words, width):
    lines = []
    line = []
    length = 0

    for word in words:
        if line and length + len(line) + len(word) > width:
            lines.append(spread(line, length, width))
            line = []
            length = 0
        line.append(word)
        length += len(word)

    if line:
        lines.append(" ".join(line))
    return lines


def spread(line, length, width):
    if len(line) == 1:
        return line[0]
    gaps = len(line) - 1
    spaces = width - length
    each, extra = divmod(spaces, gaps)
    out = ""
    for i, word in enumerate(line[:-1]):
        out += word + " " * (each + (1 if i < extra else 0))
    return out + line[-1]


def main():
    parser = argparse.ArgumentParser(description="Justify text to a fixed width")
    parser.add_argument("file", nargs="?", help="text file (reads stdin if left out)")
    parser.add_argument("-w", "--width", type=int, default=40)
    args = parser.parse_args()

    if args.file:
        with open(args.file) as f:
            text = f.read()
    else:
        text = sys.stdin.read()

    paragraphs = [p.split() for p in text.split("\n\n") if p.strip()]
    for i, words in enumerate(paragraphs):
        if i:
            print()
        for line in justify(words, args.width):
            print(line)


if __name__ == "__main__":
    main()
