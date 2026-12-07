# Bowling Score

Works out the score for a ten pin bowling game. You type the rolls the way they look on a scoresheet and it prints the running total for each frame.

- `X` is a strike
- `/` is a spare
- `-` is a miss (zero pins)
- numbers are just how many pins went down

## Run

    python bowling.py X X X X X X X X X X X X     # perfect game, 300
    python bowling.py 9- 9- 9- 9- 9- 9- 9- 9- 9- 9-
    python bowling.py                              # asks you for the rolls
