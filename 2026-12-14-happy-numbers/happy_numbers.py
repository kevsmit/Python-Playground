import sys


def digit_square_sum(n):
    total = 0
    while n > 0:
        n, digit = divmod(n, 10)
        total += digit * digit
    return total


def happy_path(n):
    """Return the numbers visited and whether n is happy."""
    seen = []
    while n != 1 and n not in seen:
        seen.append(n)
        n = digit_square_sum(n)
    seen.append(n)
    return seen, n == 1


def main():
    args = sys.argv[1:]

    if args and args[0].isdigit():
        n = int(args[0])
        path, happy = happy_path(n)
        print(" -> ".join(str(x) for x in path))
        if happy:
            print(f"{n} is happy! ({len(path) - 1} steps to reach 1)")
        else:
            print(f"{n} is not happy, it got stuck in a loop at {path[-1]}")
        return

    limit = 100
    if args and args[0] == "--upto" and len(args) > 1:
        limit = int(args[1])

    happy = [n for n in range(1, limit + 1) if happy_path(n)[1]]
    print(f"Happy numbers from 1 to {limit}:")
    print(", ".join(str(x) for x in happy))
    print(f"{len(happy)} out of {limit} are happy")


if __name__ == "__main__":
    main()
