"""Print Pascal's triangle.

Each number is the sum of the two numbers above it.
Use --odd to only show odd numbers as stars, which draws
a Sierpinski triangle.
"""

import sys


def next_row(row):
    return [1] + [row[i] + row[i + 1] for i in range(len(row) - 1)] + [1]


def make_triangle(n):
    rows = []
    row = [1]
    for _ in range(n):
        rows.append(row)
        row = next_row(row)
    return rows


def show_numbers(rows):
    width = len(str(max(rows[-1])))
    lines = [" ".join(str(x).center(width) for x in row) for row in rows]
    longest = len(lines[-1])
    for line in lines:
        print(line.center(longest))


def show_odd(rows):
    longest = len(rows[-1]) * 2 - 1
    for row in rows:
        line = " ".join("*" if x % 2 else " " for x in row)
        print(line.center(longest))


def main():
    args = sys.argv[1:]
    odd = "--odd" in args
    args = [a for a in args if a != "--odd"]

    n = 10
    if args:
        try:
            n = int(args[0])
        except ValueError:
            print("Number of rows has to be a whole number.")
            return
    if n < 1:
        print("Need at least 1 row.")
        return

    rows = make_triangle(n)
    if odd:
        show_odd(rows)
    else:
        show_numbers(rows)
        print()
        print(f"Row {n} adds up to {sum(rows[-1])} (that's 2^{n - 1})")


if __name__ == "__main__":
    main()
