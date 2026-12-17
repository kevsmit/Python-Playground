# Magic Square

Makes a magic square, which is a grid of numbers where every row, column and both diagonals add up to the same total. Uses each number from 1 up to n*n exactly once.

Works for odd sizes (3, 5, 7...) and sizes that are multiples of 4 (4, 8, 12...). Sizes like 6 and 10 are trickier so I skipped them for now.

It also double checks the square at the end to make sure it actually works.

## Run

    python magic_square.py 5

Or run it with nothing and it'll ask for a size:

    python magic_square.py
