import sys


def solve(n):
    """Find every way to place n queens on an n x n board so none attack each other."""
    solutions = []
    cols = [0] * n
    used_cols = set()
    used_diag1 = set()  # row - col
    used_diag2 = set()  # row + col

    def place(row):
        if row == n:
            solutions.append(cols[:])
            return
        for col in range(n):
            if col in used_cols or (row - col) in used_diag1 or (row + col) in used_diag2:
                continue
            cols[row] = col
            used_cols.add(col)
            used_diag1.add(row - col)
            used_diag2.add(row + col)
            place(row + 1)
            used_cols.remove(col)
            used_diag1.remove(row - col)
            used_diag2.remove(row + col)

    place(0)
    return solutions


def draw(solution):
    n = len(solution)
    lines = []
    for col in solution:
        lines.append(" ".join("Q" if c == col else "." for c in range(n)))
    return "\n".join(lines)


def main():
    n = 8
    if len(sys.argv) > 1:
        try:
            n = int(sys.argv[1])
        except ValueError:
            print("Board size needs to be a whole number.")
            return
    if n < 1:
        print("Board size has to be at least 1.")
        return

    solutions = solve(n)
    print(f"{n} queens on a {n}x{n} board: {len(solutions)} solutions")
    if solutions:
        print("\nFirst one:\n")
        print(draw(solutions[0]))


if __name__ == "__main__":
    main()
