import sys

GRID = [
    "PYTHONX",
    "CODEAJR",
    "LOOPMAU",
    "ISTACKN",
    "STRINGT",
    "TQUEUEE",
    "GRAPHSS",
]

WORDS = ["PYTHON", "CODE", "LOOP", "STACK", "STRING", "QUEUE", "GRAPH", "LIST", "RUN", "TREE"]

# all 8 directions: right, left, down, up and the four diagonals
DIRECTIONS = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]


def find_word(grid, word):
    rows = len(grid)
    cols = len(grid[0])
    for r in range(rows):
        for c in range(cols):
            for dr, dc in DIRECTIONS:
                end_r = r + dr * (len(word) - 1)
                end_c = c + dc * (len(word) - 1)
                if not (0 <= end_r < rows and 0 <= end_c < cols):
                    continue
                if all(grid[r + dr * i][c + dc * i] == word[i] for i in range(len(word))):
                    return (r, c), (end_r, end_c)
    return None


def main():
    words = [w.upper() for w in sys.argv[1:]] or WORDS

    for row in GRID:
        print(" ".join(row))
    print()

    found = 0
    for word in words:
        spot = find_word(GRID, word)
        if spot:
            (r1, c1), (r2, c2) = spot
            print(f"{word:<8} found from row {r1 + 1}, col {c1 + 1} to row {r2 + 1}, col {c2 + 1}")
            found += 1
        else:
            print(f"{word:<8} not found")

    print(f"\n{found} of {len(words)} words found")


if __name__ == "__main__":
    main()
