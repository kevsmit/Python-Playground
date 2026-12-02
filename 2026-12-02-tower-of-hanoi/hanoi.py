import sys


def solve(n, start, end, spare, moves):
    if n == 0:
        return
    solve(n - 1, start, spare, end, moves)
    moves.append((n, start, end))
    solve(n - 1, spare, end, start, moves)


def show(pegs, n):
    for row in range(n - 1, -1, -1):
        line = ""
        for name in "ABC":
            peg = pegs[name]
            if row < len(peg):
                size = peg[row]
                line += ("=" * size).center(n * 2 + 1) + " "
            else:
                line += "|".center(n * 2 + 1) + " "
        print(line)
    print("".join(name.center(n * 2 + 1) + " " for name in "ABC"))
    print()


def main():
    n = 3
    if len(sys.argv) > 1:
        n = int(sys.argv[1])
    if n < 1 or n > 10:
        print("pick between 1 and 10 disks")
        return

    moves = []
    solve(n, "A", "C", "B", moves)

    pegs = {"A": list(range(n, 0, -1)), "B": [], "C": []}
    show(pegs, n)
    for i, (disk, frm, to) in enumerate(moves, 1):
        pegs[to].append(pegs[frm].pop())
        print(f"move {i}: disk {disk} from {frm} to {to}")
        if n <= 4:
            show(pegs, n)

    print(f"done in {len(moves)} moves (2^{n} - 1 = {2 ** n - 1})")


if __name__ == "__main__":
    main()
