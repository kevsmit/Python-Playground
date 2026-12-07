"""Score a ten pin bowling game from a string of rolls."""
import sys


def parse_rolls(line):
    """Turn something like 'X 7/ 9- ...' into a list of pin counts."""
    rolls = []
    for ch in line.replace(" ", "").upper():
        if ch == "X":
            rolls.append(10)
        elif ch == "/":
            rolls.append(10 - rolls[-1])
        elif ch == "-":
            rolls.append(0)
        elif ch.isdigit():
            rolls.append(int(ch))
        else:
            raise ValueError(f"don't know what '{ch}' means")
    return rolls


def score_game(rolls):
    """Return a list of running totals, one per frame."""
    totals = []
    total = 0
    i = 0
    for frame in range(10):
        if i >= len(rolls):
            break
        if rolls[i] == 10:  # strike
            total += 10 + sum(rolls[i + 1:i + 3])
            i += 1
        elif i + 1 < len(rolls) and rolls[i] + rolls[i + 1] == 10:  # spare
            total += 10 + sum(rolls[i + 2:i + 3])
            i += 2
        else:
            total += sum(rolls[i:i + 2])
            i += 2
        totals.append(total)
    return totals


def main():
    if len(sys.argv) > 1:
        line = " ".join(sys.argv[1:])
    else:
        line = input("Enter rolls (X = strike, / = spare, - = miss): ")
    try:
        rolls = parse_rolls(line)
    except (ValueError, IndexError) as e:
        print("Bad input:", e)
        return
    totals = score_game(rolls)
    for n, t in enumerate(totals, 1):
        print(f"Frame {n:>2}: {t}")
    if totals:
        print("Final score:", totals[-1])


if __name__ == "__main__":
    main()
