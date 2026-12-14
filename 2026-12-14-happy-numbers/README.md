# Happy Numbers

A number is happy if you keep replacing it with the sum of the squares of its digits and eventually land on 1. If it never gets to 1 it gets stuck going around in a loop forever.

Example: 19 -> 1 + 81 = 82 -> 64 + 4 = 68 -> 36 + 64 = 100 -> 1. So 19 is happy.

## Run

List the happy numbers from 1 to 100:

    python happy_numbers.py

Pick a different limit:

    python happy_numbers.py --upto 500

Check one number and see each step:

    python happy_numbers.py 19
