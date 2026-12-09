import sys

MOVES = [(2, 1), (1, 2), (-1, 2), (-2, 1), (-2, -1), (-1, -2), (1, -2), (2, -1)]


def next_squares(board, size, row, col):
    spots = []
    for dr, dc in MOVES:
        r, c = row + dr, col + dc
        if 0 <= r < size and 0 <= c < size and board[r][c] == 0:
            spots.append((r, c))
    return spots


def tour(size, start_row=0, start_col=0):
    board = [[0] * size for _ in range(size)]
    row, col = start_row, start_col
    board[row][col] = 1

    for step in range(2, size * size + 1):
        options = next_squares(board, size, row, col)
        if not options:
            return None
        # Warnsdorff's rule: go to the square with the fewest onward moves
        options.sort(key=lambda sq: len(next_squares(board, size, sq[0], sq[1])))
        row, col = options[0]
        board[row][col] = step

    return board


def show(board):
    width = len(str(len(board) ** 2))
    for line in board:
        print(" ".join(str(n).rjust(width) for n in line))


def main():
    size = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    start_row = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    start_col = int(sys.argv[3]) if len(sys.argv) > 3 else 0

    if not (0 <= start_row < size and 0 <= start_col < size):
        print("Start square is off the board.")
        return

    board = tour(size, start_row, start_col)
    if board is None:
        print(f"Couldn't find a tour on a {size}x{size} board from there.")
    else:
        print(f"Knight's tour on a {size}x{size} board:\n")
        show(board)


if __name__ == "__main__":
    main()
