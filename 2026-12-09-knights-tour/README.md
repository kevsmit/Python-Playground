# Knight's Tour

Moves a chess knight around the board so it lands on every square exactly once. The numbers show the order it visited each square.

It uses Warnsdorff's rule, which just means it always jumps to the square that has the fewest moves left from it. Simple but it works most of the time.

## Run

    python knights_tour.py           # normal 8x8 board, starts top left
    python knights_tour.py 5         # 5x5 board
    python knights_tour.py 8 3 4     # 8x8 board, start at row 3 col 4

Small boards like 3x3 or 4x4 don't have a tour so it'll tell you it couldn't find one.
