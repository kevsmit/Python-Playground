import sys


def make_odd_square(n):
    # siamese method: start top middle, go up and right, drop down if the spot is taken
    square = [[0] * n for _ in range(n)]
    row, col = 0, n // 2
    for num in range(1, n * n + 1):
        square[row][col] = num
        next_row, next_col = (row - 1) % n, (col + 1) % n
        if square[next_row][next_col]:
            next_row, next_col = (row + 1) % n, col
        row, col = next_row, next_col
    return square


def make_doubly_even_square(n):
    # fill 1..n*n in order, then flip the numbers on the diagonals of each 4x4 block
    square = [[r * n + c + 1 for c in range(n)] for r in range(n)]
    for r in range(n):
        for c in range(n):
            if (r % 4 == c % 4) or ((r % 4) + (c % 4) == 3):
                square[r][c] = n * n + 1 - square[r][c]
    return square


def make_square(n):
    if n % 2 == 1:
        return make_odd_square(n)
    if n % 4 == 0:
        return make_doubly_even_square(n)
    return None


def is_magic(square):
    n = len(square)
    target = sum(square[0])
    sums = [sum(row) for row in square]
    sums += [sum(square[r][c] for r in range(n)) for c in range(n)]
    sums.append(sum(square[i][i] for i in range(n)))
    sums.append(sum(square[i][n - 1 - i] for i in range(n)))
    return all(s == target for s in sums)


def show(square):
    width = len(str(len(square) ** 2))
    for row in square:
        print(" ".join(str(x).rjust(width) for x in row))


def main():
    if len(sys.argv) > 1:
        text = sys.argv[1]
    else:
        text = input("Size of the square (3 or more): ")

    try:
        n = int(text)
    except ValueError:
        print("That's not a number.")
        return

    if n < 3:
        print("Needs to be at least 3.")
        return

    square = make_square(n)
    if square is None:
        print(f"Sorry, sizes like {n} (even but not a multiple of 4) aren't supported yet.")
        return

    show(square)
    print()
    print(f"Every row, column and diagonal adds up to {n * (n * n + 1) // 2}")
    print("Checked:", "yep it's magic" if is_magic(square) else "something went wrong")


if __name__ == "__main__":
    main()
