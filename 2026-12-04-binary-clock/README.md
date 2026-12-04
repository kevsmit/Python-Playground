# Binary Clock

Prints the time as a binary clock. Each digit of HH:MM:SS gets its own
column, and the rows are worth 8, 4, 2 and 1. A filled dot (O) means that
bit is on, so you add up the rows to get the digit.

Uses the current time unless you give it one.

## Run

    python binary_clock.py            # right now
    python binary_clock.py 13:45:07   # a specific time
