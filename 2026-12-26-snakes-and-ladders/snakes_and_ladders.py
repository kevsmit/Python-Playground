"""Simulate Snakes and Ladders to see how long games usually take."""

import random
import sys

LAST_SQUARE = 100

# landing on the first square moves you to the second
LADDERS = {4: 14, 9: 31, 20: 38, 28: 84, 40: 59, 51: 67, 63: 81, 71: 91}
SNAKES = {17: 7, 54: 34, 62: 19, 64: 60, 87: 24, 93: 73, 95: 75, 99: 78}
JUMPS = {**LADDERS, **SNAKES}


def move(position, roll):
    """Return the new square after a roll."""
    target = position + roll
    if target > LAST_SQUARE:
        return position  # need an exact roll to finish
    return JUMPS.get(target, target)


def play():
    """Play one solo game and return (rolls, ladders hit, snakes hit)."""
    position = rolls = ladders = snakes = 0
    while position != LAST_SQUARE:
        roll = random.randint(1, 6)
        landed = position + roll
        rolls += 1
        if landed in LADDERS:
            ladders += 1
        elif landed in SNAKES:
            snakes += 1
        position = move(position, roll)
    return rolls, ladders, snakes


def main():
    try:
        games = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
    except ValueError:
        sys.exit("Number of games must be a whole number.")
    if games < 1:
        sys.exit("Play at least 1 game.")

    results = [play() for _ in range(games)]
    rolls = [r[0] for r in results]

    print(f"Games played:    {games}")
    print(f"Average rolls:   {sum(rolls) / games:.1f}")
    print(f"Shortest game:   {min(rolls)}")
    print(f"Longest game:    {max(rolls)}")
    print(f"Ladders a game:  {sum(r[1] for r in results) / games:.1f}")
    print(f"Snakes a game:   {sum(r[2] for r in results) / games:.1f}")


if __name__ == "__main__":
    main()
