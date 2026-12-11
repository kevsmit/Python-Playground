# Kaprekar's Routine

Pick any 4 digit number (as long as the digits aren't all the same). Sort the digits biggest to smallest, then smallest to biggest, and subtract. Do it again with the answer. You always land on 6174 and it never takes more than 7 tries.

This script shows each step.

## Run

    python kaprekar.py 3524

Numbers under 1000 get padded with zeros, so 42 is treated as 0042.

To check every number and see the most steps it ever takes:

    python kaprekar.py --stats
