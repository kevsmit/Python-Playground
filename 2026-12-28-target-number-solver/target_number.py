"""Find a way to reach a target number using + - * / on a set of numbers."""

import random
import sys


def solve(numbers, target):
    """Return (value, expression) for the closest result to target.

    Each number is used at most once. Only positive whole number
    results are allowed along the way.
    """
    best = None
    seen = set()

    def search(items):
        nonlocal best
        key = tuple(sorted(value for value, _ in items))
        if key in seen:
            return False
        seen.add(key)

        for value, text in items:
            if best is None or abs(value - target) < abs(best[0] - target):
                best = (value, text)
        if best[0] == target:
            return True

        for i in range(len(items)):
            for j in range(i + 1, len(items)):
                rest = [items[k] for k in range(len(items)) if k not in (i, j)]
                for result in combine(items[i], items[j]):
                    if search(rest + [result]):
                        return True
        return False

    search([(n, str(n)) for n in numbers])
    return best


def combine(first, second):
    """List every useful result of joining two (value, text) pairs."""
    (a, a_text), (b, b_text) = sorted([first, second], reverse=True)
    results = [(a + b, f"({a_text} + {b_text})")]
    if a > b:
        results.append((a - b, f"({a_text} - {b_text})"))
    if b > 1:  # multiplying or dividing by 1 changes nothing
        results.append((a * b, f"({a_text} * {b_text})"))
        if a % b == 0:
            results.append((a // b, f"({a_text} / {b_text})"))
    return results


def random_puzzle():
    big = random.sample([25, 50, 75, 100], 2)
    small = [random.randint(1, 10) for _ in range(4)]
    return random.randint(100, 999), big + small


def main():
    args = sys.argv[1:]
    if args:
        try:
            target, *numbers = [int(arg) for arg in args]
        except ValueError:
            sys.exit("Please use whole numbers only.")
        if not 1 <= len(numbers) <= 6 or min(numbers + [target]) < 1:
            sys.exit("Usage: python target_number.py TARGET N1 [N2 ... up to N6]"
                     " (all 1 or higher)")
    else:
        target, numbers = random_puzzle()

    print("Numbers:", ", ".join(map(str, numbers)))
    print("Target: ", target)

    value, text = solve(numbers, target)
    if text.startswith("("):
        text = text[1:-1]
    print(f"{'Solved: ' if value == target else 'Closest:'} {text} = {value}")


if __name__ == "__main__":
    main()
