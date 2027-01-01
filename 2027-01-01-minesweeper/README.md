# Minesweeper

Minesweeper in the terminal. Open every square that isn't a mine to win. The
numbers show how many mines are touching that square. Your first move is always
safe.

## How to run

```
python minesweeper.py
```

Change the board size or number of mines:

```
python minesweeper.py --size 10 --mines 15
```

## Controls

- `3 4` opens row 3, column 4
- `f 3 4` adds or removes a flag
- `q` quits
