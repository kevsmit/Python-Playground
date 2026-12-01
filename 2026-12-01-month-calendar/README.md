# Month Calendar

Prints a small calendar for one month, like the `cal` command.
It works out leap years and what day the month starts on by
itself instead of using Python's calendar module.

If you're looking at the current month, today shows up as `**`.

## Run

    python calendar_print.py          # this month
    python calendar_print.py 2        # February this year
    python calendar_print.py 2 2028   # February 2028
