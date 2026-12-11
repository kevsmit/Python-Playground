"""Kaprekar's routine for 4 digit numbers.

Take a number, sort its digits high to low and low to high,
subtract the small one from the big one, and repeat.
You always end up at 6174 within 7 steps (as long as the
digits aren't all the same).
"""

import sys

KAPREKAR = 6174


def step(n):
    digits = f"{n:04d}"
    big = int("".join(sorted(digits, reverse=True)))
    small = int("".join(sorted(digits)))
    return big, small, big - small


def run(n):
    if not 0 < n < 10000:
        raise ValueError("number has to be between 1 and 9999")
    if len(set(f"{n:04d}")) == 1:
        raise ValueError("digits can't all be the same")

    steps = []
    while n != KAPREKAR:
        big, small, n = step(n)
        steps.append((big, small, n))
    return steps


def most_steps():
    counts = {}
    for n in range(1, 10000):
        try:
            counts[n] = len(run(n))
        except ValueError:
            pass
    worst = max(counts.values())
    how_many = sum(1 for c in counts.values() if c == worst)
    return worst, how_many


def main():
    if len(sys.argv) < 2:
        print("usage: python kaprekar.py NUMBER")
        print("       python kaprekar.py --stats")
        return

    if sys.argv[1] == "--stats":
        worst, how_many = most_steps()
        print(f"Longest it takes is {worst} steps ({how_many} numbers need that many)")
        return

    try:
        steps = run(int(sys.argv[1]))
    except ValueError as e:
        print(f"error: {e}")
        return

    for big, small, result in steps:
        print(f"{big:04d} - {small:04d} = {result:04d}")
    print(f"got to {KAPREKAR} in {len(steps)} steps")


if __name__ == "__main__":
    main()
