import sys


def edit_distance(a, b):
    # table[i][j] = steps to turn the first i letters of a into the first j letters of b
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1):
        table[i][0] = i
    for j in range(len(b) + 1):
        table[0][j] = j

    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            cost = 0 if a[i - 1] == b[j - 1] else 1
            table[i][j] = min(
                table[i - 1][j] + 1,         # delete
                table[i][j - 1] + 1,         # insert
                table[i - 1][j - 1] + cost,  # swap letter (or keep)
            )
    return table[len(a)][len(b)]


def main():
    if len(sys.argv) == 3:
        pairs = [(sys.argv[1], sys.argv[2])]
    else:
        pairs = [("kitten", "sitting"), ("flaw", "lawn"), ("python", "python"), ("", "abc")]

    for a, b in pairs:
        print(f"{a!r} -> {b!r}: {edit_distance(a, b)} edits")


if __name__ == "__main__":
    main()
