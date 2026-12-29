# Nim Game

Play Nim against the computer. On your turn, take any number of stones from one
pile. Whoever takes the last stone wins. The computer uses the XOR trick, so
it's hard to beat if you make a mistake.

## How to run

Random piles:

```
python nim.py
```

Pick your own piles:

```
python nim.py 3 4 5
```

Add `--second` to let the computer go first.
