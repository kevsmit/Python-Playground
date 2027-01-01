"""Play Minesweeper in the terminal."""

import argparse
import random


def neighbors(row, col, size):
    """Return the squares touching this one."""
    return [
        (r, c)
        for r in range(max(0, row - 1), min(size, row + 2))
        for c in range(max(0, col - 1), min(size, col + 2))
        if (r, c) != (row, col)
    ]


def place_mines(size, count, safe):
    """Pick random mine squares, leaving the first square safe."""
    squares = [(r, c) for r in range(size) for c in range(size) if (r, c) != safe]
    return set(random.sample(squares, count))


def count_mines(square, mines, size):
    return sum(n in mines for n in neighbors(*square, size))


def reveal(start, mines, shown, flags, size):
    """Open a square, and keep spreading while there are no mines nearby."""
    stack = [start]
    while stack:
        square = stack.pop()
        if square in shown or square in flags:
            continue
        shown.add(square)
        if count_mines(square, mines, size) == 0:
            stack.extend(neighbors(*square, size))


def draw(size, mines, shown, flags, show_mines=False):
    print("\n    " + " ".join(f"{c + 1:>2}" for c in range(size)))
    for r in range(size):
        cells = []
        for c in range(size):
            square = (r, c)
            if show_mines and square in mines:
                cells.append("*")
            elif square in flags:
                cells.append("F")
            elif square in shown:
                cells.append(str(count_mines(square, mines, size) or "."))
            else:
                cells.append("#")
        print(f"{r + 1:>3} " + " ".join(f"{cell:>2}" for cell in cells))
    print(f"Flags: {len(flags)}")


def parse_move(text, size):
    """Turn '3 4' or 'f 3 4' into (is_flag, square)."""
    parts = text.lower().split()
    is_flag = bool(parts) and parts[0] == "f"
    if is_flag:
        parts = parts[1:]
    if len(parts) != 2:
        raise ValueError("Type a row and column, like 3 4 or f 3 4")
    try:
        row, col = int(parts[0]) - 1, int(parts[1]) - 1
    except ValueError:
        raise ValueError("Row and column need to be whole numbers") from None
    if not (0 <= row < size and 0 <= col < size):
        raise ValueError(f"Row and column need to be from 1 to {size}")
    return is_flag, (row, col)


def play(size, mine_count):
    mines, shown, flags = set(), set(), set()
    print(f"There are {mine_count} mines.")
    print("Type 'row col' to open a square, 'f row col' to flag one, q to quit.")

    while len(shown) < size * size - mine_count:
        draw(size, mines, shown, flags)
        try:
            text = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if text.lower() == "q":
            return
        try:
            is_flag, square = parse_move(text, size)
        except ValueError as error:
            print(error)
            continue

        if square in shown:
            print("That square is already open")
        elif is_flag:
            flags ^= {square}
        elif square in flags:
            print("That square is flagged, unflag it first")
        else:
            # mines go down after the first move so you can't lose right away
            if not mines:
                mines = place_mines(size, mine_count, square)
            if square in mines:
                draw(size, mines, shown, flags, show_mines=True)
                print("Boom! You hit a mine.")
                return
            reveal(square, mines, shown, flags, size)

    draw(size, mines, shown, flags, show_mines=True)
    print("You cleared the board!")


def main():
    parser = argparse.ArgumentParser(description="Play Minesweeper")
    parser.add_argument("--size", type=int, default=8, help="board size (default 8)")
    parser.add_argument("--mines", type=int, default=10, help="mines (default 10)")
    args = parser.parse_args()
    if not 2 <= args.size <= 20:
        parser.error("size must be from 2 to 20")
    if not 1 <= args.mines < args.size * args.size:
        parser.error("mines must be at least 1 and leave one square free")
    play(args.size, args.mines)


if __name__ == "__main__":
    main()
